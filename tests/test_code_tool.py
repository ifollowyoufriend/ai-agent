from agent.tools.code import read_file, write_file


def test_read_and_write_file(tmp_path):
    file = tmp_path / "example.txt"

    write_file(str(file), "Hello, World!")

    result = read_file(str(file))

    assert result == "Hello, World!"