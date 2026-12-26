import colout_cmake


def theme(context):
    # Share configuration and build messages with the other CMake backends.
    context, rules = colout_cmake.theme(context)
    rules.extend([
        # Link (make)
        [ "^(Linking .* )(library|executable) (.*)$",
          "blue", "normal,normal,bold" ],
        # make errors
        [ r"make\[[0-9]+\].*", "yellow"],
        [ r"(make: \*\*\* \[.+\] )(.* [0-9]+)", "red", "normal,bold"],
        # progress percentage (make)
        [ r"^(\[\s*[0-9]+%\])","Scale" ]
    ])
    return context, rules
