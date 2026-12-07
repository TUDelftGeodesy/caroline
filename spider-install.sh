#!/bin/bash
#
# installs caroline on Spider

set -e

CWD=$(pwd)

source "${CWD}/scripts/imports.sh"

if [ $# -eq 0 ]; then
    CONFIG_FILE="config/spider-config.yaml"
elif [ $# -eq 1 ]; then
    CONFIG_FILE="$1"
else
    echo "Usage: $0 [configuration_file]"
    exit 1
fi

CONFIG_FILE=$(realpath "${CONFIG_FILE}")

# Create a temporary bootstrap environment for the installer
echo "Creating bootstrap environment..."
BOOTSTRAP_VENV=$(mktemp -d)
trap 'rm -rf "${BOOTSTRAP_VENV}"' EXIT

python3 -m venv "${BOOTSTRAP_VENV}"
BOOTSTRAP_PYTHON="${BOOTSTRAP_VENV}/bin/python3"

# Install the bootstrap dependencies
"${BOOTSTRAP_PYTHON}" -m pip install PyYAML

# Install CAROLINE
"${BOOTSTRAP_PYTHON}" "${CWD}/caroline/spider_install.py" \
    "${CWD}" "${CONFIG_FILE}"

CAROLINE_INSTALL_DIRECTORY=$(
    "${BOOTSTRAP_PYTHON}" "${CWD}/caroline/config.py" \
        "CAROLINE_INSTALL_DIRECTORY" "${CONFIG_FILE}"
)

VENV=$(
    "${BOOTSTRAP_PYTHON}" "${CWD}/caroline/config.py" \
        "CAROLINE_VIRTUAL_ENVIRONMENT_DIRECTORY" "${CONFIG_FILE}"
)

# Activate the permanent CAROLINE environment
source "${VENV}/bin/activate"

echo "Updating contextual data..."
bash "${CAROLINE_INSTALL_DIRECTORY}/scripts/manage-contextual-data.sh" "verbose"
echo "Finished updating contextual data!"

echo "Adding download configurations and area-track-lists..."
python3 "${CAROLINE_INSTALL_DIRECTORY}/caroline/preparation.py" "installation"
echo "Added download configurations and area-track-lists!"

echo "Finished installation!"