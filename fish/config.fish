if status is-interactive; and test "$hostname" = pca-workstation; and test -n "$REX_BLOCK"
    set -gx REX_REMOTE 1
    set -q fish_color_host_remote; and set -g fish_color_host $fish_color_host_remote
end

set -x COLORTERM truecolor

set -gx EDITOR hx
set -gx SYSTEMD_EDITOR hx

# Package managers
## Bun
set -x BUN_INSTALL $HOME/.bun
fish_add_path "$BUN_INSTALL/bin"
# Bun end

## Pnpm
set -x PNPM_HOME $HOME/.local/share/pnpm
fish_add_path "$PNPM_HOME"
## Pnpm end

## Cargo
fish_add_path "$HOME/.cargo/bin"
## Cargo end

direnv hook fish | source
set -x DIRENV_LOG_FORMAT ''

fzf --fish | source

if command -q fcitx5
    set -gx XMODIFIERS @im=fcitx
    # set -gx GTK_IM_MODULE fcitx
    set -gx QT_IM_MODULE fcitx
    # set -gx GLFW_IM_MODULE ibus
    # set -gx SDL_IM_MODULE fcitx
    # set -gx WEBKIT_IM_MODULE fcitx
end

# https://github.com/ajeetdsouza/zoxide/issues/626#issuecomment-1753582198
set -gx _ZO_FZF_OPTS --scheme=path --tiebreak=end,chunk,index --bind=ctrl-z:ignore,btab:up,tab:down --cycle --keep-right --border=sharp --height=45% --info=inline --layout=reverse --tabstop=1 --exit-0 --select-1
zoxide init fish | source
