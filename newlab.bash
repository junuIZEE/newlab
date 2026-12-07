newlab() {
    local result
    result=$(command newlab "$@") || return $?
    if [[ -n $result ]]; then
        printf '%s\n' "$result"
        if [[ $result == /* ]]; then
            cd -- "$result" || return
        fi
    fi
}
