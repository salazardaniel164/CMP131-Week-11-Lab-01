# Daniel E Salazar Gomez
# CMP 131-86520
# Week 11
# Lab 01
# Assigment 11
# 12/08/2026
def main():
    print("TEXT FILE OPERATIONS PROGRAM")
    print()

   
    original_content = input("Enter the content you want to write to the file:\n")

    
    with open("file.txt", "w") as file:
        file.write(original_content)

   

    
    with open("file.txt", "r") as file:
        original_file_content = file.read()

   
    print("\nOriginal File Content:")
    print(original_file_content)

    additional_content = input(
        "\nEnter additional content to append to the file:\n"
    )
    with open("file.txt", "a") as file:
        file.write("\n" + additional_content)

    with open("file.txt", "r") as file:
        updated_file_content = file.read()

    
    print("\nUpdated File Content:")
    print(updated_file_content)

   
    print("\nThe file operations were completed successfully.")



if __name__ == "__main__":
    main()