function copy
    printf '\033]52;c;'
    base64 -w0
    printf '\a'
end
