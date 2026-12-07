newlab() {
    local result status=0
    result=$(command newlab "$@") || status=$?
    if [[ -n $result ]]; then
        printf '%s\n' "$result"
        if [[ $result == /* ]]; then
            cd -- "$result" || return
        fi
    fi
    return "$status"
}
