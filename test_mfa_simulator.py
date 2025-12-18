MODULE_NAME = 'mfa_simulator'
import subprocess
from unittest.mock import patch
import ast
import traceback
MODULE_SRC_PATH = "./"
def as_file_path(module_path, module_name):
    return f"{module_path}/{module_name}.py"
def base_name(filepath):
    return filepath.split("/")[-1]
def as_module_name(filepath):
    return base_name(filepath).split(".")[0]
def is_python_file_valid(module_path, module_name=None):
    if (None == module_name):
        module_name = as_module_name(module_path)
        module_path_parts = module_path.split("/")
        module_path_parts.pop()
        module_path = "/".join(module_path_parts)
    uut = f"{module_name}.py"
    filepath = f"{module_path}/{uut}"
    try:    
        with open(filepath, 'r', encoding='utf-8') as f:
            source_code = f.read()
        ast.parse(source_code)
        return {"success": True, "message": ""}
    except SyntaxError as e:
        return {"success": False, "message": f"SyntaxError in \"{uut}\": {e}"}
    except FileNotFoundError:
        return {"success": False, "message": f"Error: File not found; check to be sure that your file is named correctly ({uut})"}
    except Exception as e:
        return {"success": False, "message": f"An unexpected error occurred while checking {uut}: {e}"}
def get_executable_output(capfd, path):
    _fail_if_file_is_missing_or_not_parsable(path)
    subprocess.run(["python", path], capture_output=False)
    return capfd.readouterr().out.split("\n")
def execute_module(capsys, module_name, module_path, run_input, load_input=None):
    _fail_if_file_is_missing_or_not_parsable(module_path, module_name)
    if (not isinstance(load_input, list)):
        load_input = [load_input]
    if (not isinstance(run_input, list)):
        run_input = [run_input]
    with patch("builtins.input", side_effect=load_input):
        import importlib
        module_path = module_path + "/" + module_name + ".py"
        spec = importlib.util.spec_from_file_location(module_name, module_path)
        module = importlib.util.module_from_spec(spec)
    with patch("builtins.input", side_effect=run_input):
        try:
            spec.loader.exec_module(module)
            return capsys.readouterr().out
        except Exception as exception:
            error_message = f"A(n) \"{str(exception)}\" error occurred."
            try:
                import sys
                exc_type, exc_value, tb = sys.exc_info()
                last_frame = None
                current_tb = tb
                while current_tb is not None:
                    last_frame = current_tb.tb_frame
                    current_tb = current_tb.tb_next
                if last_frame:
                    uut_file_name = last_frame.f_code.co_filename
                    uut_line_number = last_frame.f_lineno
                    uut_function = last_frame.f_code.co_name
                    if (uut_file_name):
                        error_message += f" Check \"{base_name(uut_file_name)}\" on line {uut_line_number}.\n\n"
            except Exception as exceptionException:
                error_message += f" Could not determine the root cause."
            assert False, "Your code has a problem: " + error_message + "\n" + traceback.format_exc()
def remove_empty_lines(output):
    newOutput = []
    for line in output:
        if ("" != line.strip()):
            newOutput.append(line)
    return newOutput;
def _fail_if_file_is_missing_or_not_parsable(module_path, module_name=None):
    is_valid = is_python_file_valid(module_path, module_name)
    assert is_valid["success"], is_valid["message"]
def assert_output_matches(capfd, path, expected, ignoreTrailingEmptyLines=True):
    output = get_executable_output(capfd, path)
    if (ignoreTrailingEmptyLines):
        while ("" == output[len(output)-1].strip()):
            output.pop()
    assert(len(output) >= 1)
    assert(len(expected) == len(output))
    assert expected == output
def assert_string_lists_same_ignore_empty_lines(expected, actual):
    for line in expected:
        if ("" == line.strip()):
            expected.pop()
    trimmedActual = []
    for line in actual:
        if ("" == line.strip()):
            actual.pop()
        else:
            trimmedActual.append(line.strip())
    assert expected == trimmedActual
def assert_console_input_output(capsys, seed, code, expected):
    actual = remove_empty_lines(execute_module(capsys, MODULE_NAME, MODULE_SRC_PATH, [seed, code]).split("\n"))
    assert_string_lists_same_ignore_empty_lines(expected, actual)
def test_program_output_TC01(capsys):
    assert_console_input_output(capsys, 33,
    "123456",
    [
        "===============================",
        "SIMULATING CODE GENERATION",
        "===============================",
        "Backup code: 698032",
        "Backup code: 275378",
        "Backup code: 762944",
        "Backup code: 344546",
        "Backup code: 956690",
        "Backup code: 981604",
        "Backup code: 390760",
        "Backup code: 602233",
        "Backup code: 783524",
        "Backup code: 658550",
        "===============================",
        "SIMULATING CODE USE",
        "===============================",
        "You have 10 codes remaining.",
        "Access Denied"
    ])
def test_program_output_TC02(capsys):
    assert_console_input_output(capsys, 33,
    "344546",
    [
        "===============================",
        "SIMULATING CODE GENERATION",
        "===============================",
        "Backup code: 698032",
        "Backup code: 275378",
        "Backup code: 762944",
        "Backup code: 344546",
        "Backup code: 956690",
        "Backup code: 981604",
        "Backup code: 390760",
        "Backup code: 602233",
        "Backup code: 783524",
        "Backup code: 658550",
        "===============================",
        "SIMULATING CODE USE",
        "===============================",
        "You have 10 codes remaining.",
        "Access Granted",
        "You have 9 codes remaining.",
        "Backup code: 698032",
        "Backup code: 275378",
        "Backup code: 762944",
        "Backup code: 956690",
        "Backup code: 981604",
        "Backup code: 390760",
        "Backup code: 602233",
        "Backup code: 783524",
        "Backup code: 658550"
    ])
def test_program_output_TC03(capsys):
    assert_console_input_output(capsys, 0,
    "985440",
    [
        "===============================",
        "SIMULATING CODE GENERATION",
        "===============================",
        "Backup code: 985440",
        "Backup code: 503958",
        "Backup code: 894772",
        "Backup code: 541001",
        "Backup code: 142450",
        "Backup code: 371493",
        "Backup code: 636110",
        "Backup code: 609532",
        "Backup code: 524604",
        "Backup code: 921872",
        "===============================",
        "SIMULATING CODE USE",
        "===============================",
        "You have 10 codes remaining.",
        "Access Granted",
        "You have 9 codes remaining.",
        "Backup code: 503958",
        "Backup code: 894772",
        "Backup code: 541001",
        "Backup code: 142450",
        "Backup code: 371493",
        "Backup code: 636110",
        "Backup code: 609532",
        "Backup code: 524604",
        "Backup code: 921872"
    ])