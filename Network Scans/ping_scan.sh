#!/bin/bash

set -euo pipefail

function validate_root() {

    if [[ $EUID -ne 0 ]]; then
        echo "This script must run as root" >&2
        exit 1
    fi
    
}

function validate_path {

    local dir="$1"

    if [ ! -d "$dir" ]; then
        echo "Creating directory: $dir"
        mkdir -v "$dir"
    fi

}

function validate_network {

    if ! curl -s --max-time 2 https://google.com >/dev/null 2>&1; then
        echo "Cannot establish network connection"
        exit 1
    fi

}

function main() {

    subdomain="192.168.1.0"
    sub_mask=24
    timestamp=$(date +"%Y-%m-%d")
    dir="/home/Scans"
    
    validate_path "$dir"
    validate_network

    nmap -sP "${subdomain}/${sub_mask}" -oX "${dir}/${timestamp}_scanr.xml"

}


main "$@"

