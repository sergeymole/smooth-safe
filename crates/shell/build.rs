// Modified 2026-12-30 for private privacy and recovery review. See REVIEW.md.
//! Gives the program its icon, its manifest and what Explorer says about it.
fn main() {
    println!("cargo:rerun-if-changed=res");
    let trial = std::env::var_os("CARGO_FEATURE_PREVIEW_ONLY").is_some();
    let mut r = winresource::WindowsResource::new();
    r.set_icon("res/smooth.ico")
        .set_manifest_file("res/smooth.manifest")
        .set("ProductName", "Smooth")
        .set("FileDescription", if trial { "Smooth Preview 0.7.1 (restricted)" } else { "Smooth (private privacy review 071)" })
        .set("CompanyName", "Smooth contributors")
        .set("OriginalFilename", "smooth.exe")
        .set("InternalName", "smooth")
        .set("LegalCopyright", "Smooth contributors, GPL-3.0");
    if let Err(e) = r.compile() {
        // The program works without it, for those who build without the resource compiler.
        assert!(!trial, "Preview must embed the application manifest and icon: {e}");
        println!("cargo:warning=no icon: {e}");
    }
}
