// Private review, 2026-12-30. The restricted binary accepts no privileged modes.
pub fn command(args: &[String]) -> Option<&'static str> {
    match args {
        [] => Some("--try"),
        [a] if a == "--try" => Some("--try"),
        [a] if a == "--quit" => Some("--quit"),
        [a, b] if a == "--quit" && b == "--try" => Some("--quit"),
        [a] if a == "--version" => Some("--version"),
        [a] if matches!(a.as_str(), "--help" | "-h" | "/?") => Some("--help"),
        _ => None,
    }
}
#[cfg(test)]
mod tests {
    use super::command;
    fn args(s: &str) -> Vec<String> {
        s.split_whitespace().map(String::from).collect()
    }
    #[test]
    fn double_click_and_try_are_identical() {
        assert_eq!(command(&[]), Some("--try"));
        assert_eq!(command(&args("--try")), Some("--try"));
    }
    #[test]
    fn preview_can_exit_and_identify_itself() {
        for arg in ["--quit", "--quit --try"] {
            assert_eq!(command(&args(arg)), Some("--quit"));
        }
        assert_eq!(command(&args("--version")), Some("--version"));
        for arg in ["--help", "-h", "/?"] {
            assert_eq!(command(&args(arg)), Some("--help"));
        }
    }
    #[test]
    fn unknown_modes_and_extra_parameters_fail_closed() {
        for arg in [
            "--install",
            "--uninstall",
            "--restore",
            "--guard 7",
            "--watch 7",
            "--handover 1 2",
            "--claude-statusline",
            "--render",
            "--try --install",
            "--quit --restore",
            "--quit --try extra",
            "--normal",
            "--version foo",
        ] {
            assert_eq!(command(&args(arg)), None, "{arg}");
        }
    }
}
