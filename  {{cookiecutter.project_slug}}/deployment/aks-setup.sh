#!/usr/bin/env bash
set -euo pipefail

# --- Configuration Variables ---
ISTIO_NAMESPACE="istio-system"
APP_NAMESPACE="grpc-app"
RELEASE_ISTIO_BASE="istio-base"
RELEASE_ISTIOD="istiod"
RELEASE_KEDA="keda"
HELM_REPO_ISTIO="https://istio-release.storage.googleapis.com/charts"
HELM_REPO_KEDA="https://kedacore.github.io/charts"
PROM_NAMESPACE="monitoring"

# --- Helper Functions ---
function ensure_helm_repo() {
  local name=$1 url=$2
  if ! helm repo list | awk '{print $1}' | grep -qx "$name"; then
    helm repo add "$name" "$url"
  fi
}

function ensure_namespace() {
  local ns=$1
  if ! kubectl get namespace "$ns" &>/dev/null; then
    kubectl create namespace "$ns"
  fi
}

# 1. Add Helm repositories idempotently
ensure_helm_repo istio-release "$HELM_REPO_ISTIO"
ensure_helm_repo kedacore    "$HELM_REPO_KEDA"
helm repo update

# 2. Ensure required namespaces
ensure_namespace "$ISTIO_NAMESPACE"
ensure_namespace "$APP_NAMESPACE"
ensure_namespace "$PROM_NAMESPACE"

# 3. Install or upgrade Istio base (CRDs)
helm upgrade --install "$RELEASE_ISTIO_BASE" istio-release/base \
  --namespace "$ISTIO_NAMESPACE" \
  --wait

# 4. Install or upgrade Istiod (xDS control plane)
helm upgrade --install "$RELEASE_ISTIOD" istio-release/istiod \
  --namespace "$ISTIO_NAMESPACE" \
  --set global.mtls.enabled=true \
  --wait

# 5. (Optional) Istio Gateway for external gRPC
# helm upgrade --install istio-ingress istio-release/gateway \
#   --namespace "$ISTIO_NAMESPACE" --wait

# 6. Install or upgrade KEDA operator
helm upgrade --install "$RELEASE_KEDA" kedacore/keda \
  --namespace "$APP_NAMESPACE" \
  --wait

# 7. Apply ScaledObject for gRPC active streams
cat <<EOF | kubectl apply -f -
apiVersion: keda.sh/v1alpha1
kind: ScaledObject
metadata:
  name: grpc-active-streams
  namespace: $APP_NAMESPACE
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: grpc-backend
  pollingInterval: 30
  cooldownPeriod: 300
  minReplicaCount: 1
  maxReplicaCount: 10
  triggers:
    - type: prometheus
      metadata:
        serverAddress: http://prometheus.$PROM_NAMESPACE.svc.cluster.local
        metricName: grpc_active_streams_total
        query: sum(grpc_active_streams_total)
        threshold: "100"
EOF

echo "✅ Istio (xDS) and KEDA installed/configured successfully in namespaces: $ISTIO_NAMESPACE, $APP_NAMESPACE, $PROM_NAMESPACE."
