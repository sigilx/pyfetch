"""ASCII art logos for various operating systems."""

LOGOS: dict[str, list[str]] = {
    "linux": [
        "        #####          ",
        "       #######         ",
        "       ##{color}O{reset}#{color}O{reset}##        ",
        "       #########       ",
        "      ###########      ",
        "     ###########       ",
        "    ################   ",
        "   #################   ",
        "  ###################  ",
        " ##################### ",
        "#####################  ",
        "#####################  ",
        " ####################  ",
        "  ##################   ",
        "   ###############     ",
        "     ###########       ",
    ],
    "arch": [
        "                   -`                 ",
        "                  .o+`                ",
        "                 `ooo/                ",
        "                `+oooo:               ",
        "               `+oooooo:              ",
        "               -+oooooo+:             ",
        "             `/:-:++oooo+:            ",
        "            `/++++/`+++++:`           ",
        "           `/++++++++++++++:          ",
        "          `/+++ooooooooooooo/`        ",
        "         ./ooosssso++osssssso+`       ",
        "        .oossssso-````/ossssss+`      ",
        "       -osssssso.      :ssssssso.     ",
        "      :osssssss/        osssso+++.    ",
        "     /ossssssss/        +ssssooo/-    ",
        "   `/ossssso+/:-        -:/+osssso+-  ",
        "  `+sso+:-`                 `.-/+oso: ",
        " `++:.                           `-/+/",
        " .`                                 `/ ",
    ],
    "ubuntu": [
        "                             ....     ",
        "              ',:clooo:  ;:loooooo:   ",
        "           .;looooooooc loooooooooo;  ",
        "        .;looooool:,''.  ,:ooooooooo; ",
        "       ;looool;.         'coooooooloc,",
        "      ;clool'             .cooooc.  ;c",
        "         ...                ...  .'c:.",
        "       .coool.                   looo;",
        "      .looooooc                  looo;",
        "      .loooooool;              .coool ",
        "       ,loooooooooo;.        ,loool   ",
        "        .:ooooooooooc.     ,loool'    ",
        "          .':loooooool;   ,loool'     ",
        "             ..';:looo: .loool;       ",
        "                 ..';:c loool'        ",
        "                      .;lool          ",
        "                          ..          ",
    ],
    "debian": [
        "            _,met$$$$$gg.           ",
        "         ,g$$$$$$$$$$$$$$$P.        ",
        '       ,g$$P""       """Y$$.".      ',
        "      ,$$P'              `$$$.      ",
        "     ',$$P       ,ggs.     `$$b:    ",
        "     `d$$'     ,$P\"'   .    $$$     ",
        "      $$P      d$'     ,    $$P     ",
        "      $$:      $$.   -    ,d$$'     ",
        "      $$;      Y$b._   _,d$P'       ",
        '      Y$$.    `.`"Y$$$$P"\'          ',
        '      `$$b      "-.__                ',
        "       `Y$$                           ",
        "        `Y$$.                         ",
        "          `$$b.                       ",
        "            `Y$$b.                    ",
        '               `"Y$b._                ',
        '                   `"""               ',
    ],
    "fedora": [
        "             :;iii;:                  ",
        "          .;iiiiiiiiii;.              ",
        "        .;iiiiiiiiiiiiiiii;.          ",
        "       ;iiiiiiiiiiiiiiiiiiiiii;       ",
        "     .iiiiiiiiiiiiiiiiiiiiiiiiii.     ",
        "    ;iiiiiiiiiiiiiii{color}ii{reset}iiiiiiiiiiiii;  ",
        "   ;iiiiiiiiiiiiiii{color}ii{reset}iiiiiiiiiiiiiiii; ",
        "  .iiiiiiiiiiiiiiii{color}ii{reset}iiiiiiiiiiiiiiiii.",
        "  ;iiiiiiiiiiiiiii{color}ii{reset}iiiiiiiiiiiiiiiii; ",
        "  ;iiiiiiiiiiiiii{color}ii{reset}iiiiiiiiiiiiiiiiii; ",
        "  ;iiiiiiiiiiiii{color}ii{reset}iiiiiiiiiiiiiiiiii;  ",
        "  ;iiiiiiiiiiii{color}ii{reset}iiiiiiiiiiiiiiiiii;   ",
        "  .iiiiiiiiiii{color}ii{reset}iiiiiiiiiiiiiiiiii.    ",
        "   ;iiiiiiiiii{color}ii{reset}iiiiiiiiiiiiiiiii;     ",
        "    ;iiiiiiiii{color}ii{reset}iiiiiiiiiiiiiiii;      ",
        "     .iiiiiiii{color}ii{reset}iiiiiiiiiiiiiii.       ",
        "       ;iiiiiii{color}ii{reset}iiiiiiiiiiii;         ",
        "        .;iiiiii{color}ii{reset}iiiiiiiiii.          ",
        "           .;iiii{color}ii{reset}iiiiii;.            ",
        "              :i{color}ii{reset}iiii:                ",
        "                ;{color}ii{reset}iii;                 ",
        "                 .;{color}i{reset}i;.                  ",
        "                   ..                   ",
    ],
    "alpine": [
        "       .hddddddddddddddddddddddh.           ",
        "      :dddddddddddddddddddddddddd:          ",
        "     /dddddddddddddddddddddddddddd/         ",
        "    +dddddddddddddddddddddddddddddd+        ",
        "  `sdddddddddddddddddddddddddddddddds`      ",
        " `ydddddddddddd++hdddddddddddddddddddy`     ",
        ".hddddddddddd+`  `+ddddh:-sdddddddddddh.    ",
        "hdddddddddd+`      `+y:    .sddddddddddh    ",
        "ddddddddh+`   `//`   `.`     -sddddddddd    ",
        "ddddddh+`   `/hddh/`   `:s-    -sddddddd    ",
        "ddddh+`   `/+/dddddh/`   `/+s-    -sddddd   ",
        "ddd+`   `/o` :dddddddh/`   `oy-    .yddd    ",
        "ddh.   ,o`   -:hddddddd+`   `o+-    `+y:    ",
        "ds.  -o` `   `:s+dddddddh/.  `oy-    `y`    ",
        "h`  ,o`  `:o-  `:y+ddddddd+`  `o+-   `y.    ",
        "h   +o-   `:s+o-/yddddddddd:   `oy.  `y.    ",
        "h.  `+y-    `:s+/ydddddddddd+   `o+` `h`    ",
        "dd-   -+s:.   `:s+hdddddddddddy:.  -o  +d   ",
        "ddh-    `oy-    .y+ddddddddddddh+-`s- `dd   ",
        "dddh:     `+y:.`-sddddddddddddddd+`h- `dd   ",
        "ddddds:.   `:s+/ydddddddddddddddddd-.sdd    ",
        "dddddddh+-`  `:y+ddddddddddddddddd+`hddd    ",
        "ddddddddddh+-` `+dddddddddddddddd+`hdddd    ",
        "ddddddddddddddy-`sdddddddddddddd+`sdddddd   ",
        "ddddddddddddddddy:sdddddddddddd+`yddddddd   ",
        "dddddddddddddddddd+ydddddddddd+`hdddddddd   ",
        "ddddddddddddddddddd/hddddddd+`+ddddddddd    ",
        "ddddddddddddddddddd:-sddddh-`sdddddddddd    ",
        "ddddddddddddddddddd:  -sh/`sddddddddddd     ",
        "ddddddddddddddddddd:    `:ydddddddddddd     ",
        "ddddddddddddddddddd:     `+dddddddddddd     ",
        "ddddddddddddddddddd/      .ddddddddddd      ",
    ],
    "macos": [
        "                    cOKxc.                  ",
        "                 .0KKKKKO.                  ",
        "               .xKKKKKKKKK.                 ",
        "             .xKKKKKKKKKKKK.                ",
        "           .xKKKKKKKKKKKKKKKK.              ",
        "         .xKKKKKKKKKKKKKKKKKKKK.            ",
        "       .xKKKKKKKKKKKKKKKKKKKKKKKK.          ",
        "     .xKKKKKKKKKKKKKKKKKKKKKKKKKKKK.        ",
        "   .xKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK.      ",
        "  .xKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK.     ",
        " .xKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK.    ",
        " .xKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK.    ",
        " .xKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK.    ",
        "  .xKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK.     ",
        "   .xKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK.      ",
        "     .xKKKKKKKKKKKKKKKKKKKKKKKKKKKK.        ",
        "       .xKKKKKKKKKKKKKKKKKKKKKKKK.          ",
        "         .xKKKKKKKKKKKKKKKKKKKK.            ",
        "           .xKKKKKKKKKKKKKKKK.              ",
        "             .xKKKKKKKKKKKK.                ",
        "               .xKKKKKKKKK.                 ",
        "                 .0KKKKKO.                  ",
        "                    cOKxc.                  ",
    ],
    "windows": [
        "                                ",
        "                                ",
        "          .:;::::;:.            ",
        "        .;dXWWWWWWWWXd;.        ",
        "      .;dXWWWWWWWWWWWWWWXd;.    ",
        "    .;dXWWWWWWWWWWWWWWWWWWXd;.  ",
        "   ;XWWWWWWWWWWWWWWWWWWWWWWWWX; ",
        "  .XWWWWWWWWWWWWWWWWWWWWWWWWWWX.",
        "  xWWWWWWWWWWWWWWWWWWWWWWWWWWWWx",
        "  xWWWWWWWWWWWWWWWWWWWWWWWWWWWWx",
        "  .XWWWWWWWWWWWWWWWWWWWWWWWWWWX.",
        "   ;XWWWWWWWWWWWWWWWWWWWWWWWWX; ",
        "    .;dXWWWWWWWWWWWWWWWWWWXd;.  ",
        "      .;dXWWWWWWWWWWWWWWXd;.    ",
        "        .;dXWWWWWWWWWWXd;.      ",
        "          .:;::::;:.            ",
        "                                ",
        "                                ",
    ],
    "generic": [
        "        .-/+oossssoo+/-.        ",
        '    "+ssssssssssssssssss+"     ',
        "  -+ssssssssssssssssssyyssss+-  ",
        " .ossssssssssssssssss{color}dMMMNy{reset}sssso.",
        "/sssssssssss{color}hdmmNNmmyNMMMMh{reset}ssssss/",
        "+sssssssss{color}hm{reset}yd{color}NMMMMMNddddy{reset}ssssssss+",
        "/ssssssss{color}hNMMMyhhyyyhmNMMMNh{reset}ssssss/",
        ".ssssssss{color}dMMMNh{reset}ssssssssss{color}hNMMMd{reset}ssssss.",
        "+ssss{color}hhhyNMMNy{reset}ssssssssssss{color}yNMMMy{reset}ssss+",
        "oss{color}yNMMMNyMMh{reset}ssssssssssssss{color}hmmmh{reset}ssso",
        "oss{color}yNMMMNyMMh{reset}ssssssssssssss{color}hmmmh{reset}ssso",
        "+ssss{color}hhhyNMMNy{reset}ssssssssssss{color}yNMMMy{reset}ssss+",
        ".ssssssss{color}dMMMNh{reset}ssssssssss{color}hNMMMd{reset}ssssss.",
        "/ssssssss{color}hNMMMyhhyyyhdNMMMNh{reset}ssssss/",
        "+sssssssss{color}dm{reset}yd{color}NMMMMMMMMddddy{reset}ssssssss+",
        "/sssssssssss{color}hdmNNNNmyNMMMMh{reset}ssssss/",
        ".ossssssssssssssssss{color}dMMMNy{reset}sssso.",
        "  -+sssssssssssssssss{color}yyy{reset}ssss+-  ",
        '    "+ssssssssssssssssss+"     ',
        "        .-/+oossssoo+/-.        ",
    ],
}

# Color mapping for each logo (which color to use for which part)
LOGO_COLORS: dict[str, str] = {
    "linux": "\033[33m",  # yellow
    "arch": "\033[36m",  # cyan
    "ubuntu": "\033[31m",  # red
    "debian": "\033[31m",  # red
    "fedora": "\033[34m",  # blue
    "alpine": "\033[34m",  # blue
    "macos": "\033[37m",  # white
    "windows": "\033[34m",  # blue
    "generic": "\033[36m",  # cyan
}


def get_logo(os_name: str) -> tuple[list[str], str]:
    """Get ASCII logo and its color for a given OS.

    Args:
        os_name: Operating system name (lowercase).

    Returns:
        Tuple of (logo_lines, primary_color).
    """
    os_lower = os_name.lower()

    # Match common OSes
    for key in ("arch", "ubuntu", "debian", "fedora", "alpine", "macos", "windows"):
        if key in os_lower:
            return LOGOS[key], LOGO_COLORS[key]

    if "linux" in os_lower:
        return LOGOS["linux"], LOGO_COLORS["linux"]

    return LOGOS["generic"], LOGO_COLORS["generic"]
