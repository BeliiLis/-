def merge_files(file_names: list, output_filename: str) -> None:
    files_data = []
    for filename in file_names:
        with open(filename, 'r', encoding='utf-8') as file:
            lines = file.readlines()
            files_data.append({
                'filename': filename,
                'line_count': len(lines),
                'content': lines
            })
    
    files_data.sort(key=lambda x: x['line_count'])
    
    with open(output_filename, 'w', encoding='utf-8') as output_file:
        for file_data in files_data:
            output_file.write(f"{file_data['filename']}\n")
            output_file.write(f"{file_data['line_count']}\n")
            output_file.writelines(file_data['content'])
            if file_data != files_data[-1]:
                output_file.write('\n')


if __name__ == "__main__":
    
    merge_files(['recipes.txt', 'Tisk-1.py', 'Tusk-2.py'], 'result.txt')
    
    print("Результат объединения файлов (result.txt):")
    with open('result.txt', 'r', encoding='utf-8') as f:
        print(f.read())