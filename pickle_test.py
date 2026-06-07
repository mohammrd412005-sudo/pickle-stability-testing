import pickle
import hashlib
import sys
import platform

def calculate_binary_hash(obj, protocol):
    try:
        binary_data = pickle.dumps(obj, protocol=protocol)
        return hashlib.sha256(binary_data).hexdigest()
    except Exception as e:
        return f"Error: {str(e)}"

def run_test_suite():
    print("==================================================")
    print("          PICKLE DETERMINISM TEST REPORT          ")
    print("==================================================")
    print(f"Operating System : {platform.system()} {platform.release()}")
    print(f"Python Version   : {sys.version.split()[0]}")
    print("==================================================\n")

    protocols = [pickle.DEFAULT_PROTOCOL, pickle.HIGHEST_PROTOCOL]

    black_box_cases = {
        "TC1_Standard_List": [10, 20, 30, 40, 50],
        "TC2_Nested_Dictionary": {
            "student_name": "Hamood Mohammed",
            "student_id": 312023705012,
            "academic_info": {"major": "Software Engineering", "year": 2026}
        },
        "TC3_Floating_Point_Precision": [0.1, 0.2, 0.3, 1.0 / 3.0],
        "TC4_Boundary_Empty_Dict": {},
        "TC5_Boundary_Empty_String": ""
    }

    recursive_list = ["apple", "banana"]
    recursive_list.append(recursive_list)
    
    all_cases = {**black_box_cases, "TC6_Recursive_Structure": recursive_list}

    for proto in protocols:
        print(f"--- Running Suite with Pickle Protocol Version: {proto} ---")
        for tc_name, tc_data in all_cases.items():
            result_hash = calculate_binary_hash(tc_data, protocol=proto)
            print(f"[{tc_name}] -> SHA-256: {result_hash}")
        print("-" * 50)

if __name__ == "__main__":
    run_test_suite()