"""Run the exact platform-independent routines from this tree in a temporary Rust harness."""
from pathlib import Path
import tempfile,subprocess
root=Path('crates')
guard=(root/'shell/src/guard.rs').read_text()
util=(root/'platform/src/util.rs').read_text()
src='use std::time::Duration;\nuse std::path::PathBuf;\n'
src+=guard[guard.index('pub const PANIC:'):guard.index('pub const PANIC:')+len('pub const PANIC: u32 = 101;')]+'\n'
src+=guard[guard.index('fn again('):guard.index('/// Everything we have changed')]+guard[guard.index('#[cfg(test)]'):]
src+=util[util.index('static PREVIEW:'):util.index('/// `%LOCALAPPDATA%')]
src+='''
fn base_data_dir()->PathBuf{PathBuf::from("sample")}
#[test]
fn restricted_directory_and_network_gate(){
 assert!(!preview());
 assert_eq!(data_dir(),PathBuf::from("sample"));
 set_preview(true);
 assert!(preview() && offline());
 assert_eq!(data_dir(),PathBuf::from("sample").join("Preview-071-Lab"));
 set_preview(false);
 assert_eq!(data_dir(),PathBuf::from("sample").join("Preview-071-Lab"));
}
'''
with tempfile.TemporaryDirectory() as t:
 code=Path(t)/'portable.rs'
 code.write_text(src)
 for name,unit in [('guard-profile',code),('arguments',root/'shell/src/preview_args.rs')]:
  exe=Path(t)/name
  subprocess.run(['rustc','--edition=2021','--test',unit,'-o',exe],check=True)
  subprocess.run([exe],check=True)
