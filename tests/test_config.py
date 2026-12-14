# tests/test_config.py
import os


def test_fs_filter_is_read_only():
    from fs_agent.toolset import make_fs_toolset, READ_ONLY_TOOLS
    toolset = make_fs_toolset(tool_filter=READ_ONLY_TOOLS)
    assert 'write_file' not in toolset.tool_filter


def test_github_filter_has_no_write_tools():
    os.environ.setdefault('GITHUB_PAT', 'dummy')
    from github_agent.toolset import READ_ONLY_TOOLS
    assert not any(name.startswith(('create_', 'update_', 'delete_', 'merge_')) for name in READ_ONLY_TOOLS)