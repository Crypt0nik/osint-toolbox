# À sourcer (bash ou zsh) : source tools/env.sh
# Monte le disque virtuel si besoin et redirige TOUTES les installations vers le SSD.

_osint_root="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
if [ ! -f "$_osint_root/.osint.conf" ]; then
  echo "osint-env : pas de .osint.conf. Lance d'abord : tools/setup.sh /Volumes/<SSD>" >&2
  return 1 2>/dev/null || exit 1
fi
# shellcheck source=/dev/null
. "$_osint_root/.osint.conf"

if [ -n "${OSINT_IMAGE:-}" ] && [ ! -d "$OSINT_HOME" ]; then
  if [ -d "$OSINT_IMAGE" ]; then
    hdiutil attach "$OSINT_IMAGE" >/dev/null 2>&1 || true
  fi
fi
if [ ! -d "$OSINT_HOME" ]; then
  echo "osint-env : $OSINT_HOME introuvable. Le SSD est-il branché ?" >&2
  return 1 2>/dev/null || exit 1
fi

export OSINT_HOME OSINT_ROOT="$_osint_root"
export MAMBA_ROOT_PREFIX="$OSINT_HOME/mamba"
export UV_TOOL_DIR="$OSINT_HOME/uv/tools" UV_TOOL_BIN_DIR="$OSINT_HOME/uv/bin"
export UV_PYTHON_INSTALL_DIR="$OSINT_HOME/uv/python" UV_CACHE_DIR="$OSINT_HOME/cache/uv"
export PIP_CACHE_DIR="$OSINT_HOME/cache/pip" PIPX_HOME="$OSINT_HOME/pipx" PIPX_BIN_DIR="$OSINT_HOME/uv/bin"
export CGO_ENABLED=0  # pas de compilateur C requis (le go de conda-forge en attend un qui n'est pas installé)
export GOPATH="$OSINT_HOME/go" GOBIN="$OSINT_HOME/go/bin" GOCACHE="$OSINT_HOME/cache/go-build" GOMODCACHE="$OSINT_HOME/go/pkg/mod"
export npm_config_prefix="$OSINT_HOME/npm" npm_config_cache="$OSINT_HOME/cache/npm"
export CARGO_HOME="$OSINT_HOME/cargo" RUSTUP_HOME="$OSINT_HOME/rustup"
export HF_HOME="$OSINT_HOME/cache/huggingface" TORCH_HOME="$OSINT_HOME/cache/torch"
export HOMEBREW_NO_AUTO_UPDATE=1

case ":$PATH:" in
  *":$OSINT_HOME/bin:"*) ;;
  *) export PATH="$OSINT_HOME/bin:$UV_TOOL_BIN_DIR:$GOBIN:$npm_config_prefix/bin:$CARGO_HOME/bin:$MAMBA_ROOT_PREFIX/envs/osint/bin:$OSINT_ROOT/tools:$PATH" ;;
esac
unset _osint_root
