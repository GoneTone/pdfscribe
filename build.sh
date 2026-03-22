#!/usr/bin/env bash
set -euo pipefail

# PDF Extract — Cross-platform build script
# Builds standalone binaries for all 6 target platforms.
# Requirements: Go 1.21+

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_DIR="$SCRIPT_DIR/skills/pdf-to-md/scripts/src/pdf-extract"
DIST_DIR="$SCRIPT_DIR/skills/pdf-to-md/scripts"

# Check Go installation
if ! command -v go &> /dev/null; then
    echo "Error: Go is not installed. Please install Go 1.21+ from https://go.dev/dl/"
    exit 1
fi

GO_VERSION=$(go version | sed -E 's/.*go([0-9]+\.[0-9]+).*/\1/')
echo "Go version: $GO_VERSION"

# Download dependencies
echo "Downloading dependencies..."
cd "$SRC_DIR"
go mod download

# Create dist directory
mkdir -p "$DIST_DIR"

# Build targets
TARGETS=(
    "windows amd64 .exe"
    "windows arm64 .exe"
    "linux amd64 "
    "linux arm64 "
    "darwin amd64 "
    "darwin arm64 "
)

echo ""
echo "Building 6 targets..."
echo "========================"

for target in "${TARGETS[@]}"; do
    read -r os arch ext <<< "$target"
    output="$DIST_DIR/pdf-extract-${os}-${arch}${ext}"
    echo -n "  ${os}/${arch}... "
    GOOS=$os GOARCH=$arch go build -o "$output" "$SRC_DIR"
    size=$(ls -l "$output" | awk '{print $5}')
    size_mb=$((size / 1048576))
    echo "OK (${size_mb}MB)"
done

echo ""
echo "========================"
echo "Build complete! Output: $DIST_DIR/"
ls -lh "$DIST_DIR"/pdf-extract-*
