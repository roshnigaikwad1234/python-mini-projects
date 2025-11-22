import os

def arrange_files(files, ext):
    files_with_ext = [file for file in files if file.endswith(ext)]
    print(files_with_ext)
    if not(os.path.exists("jpgs")):
        os.mkdir("jpgs")

    for i, file in enumerate(files_with_ext):
        os.rename(file, f"jpgs/photo-{i+1}{ext}")
        i += 1
if __name__=="__main__":
    files = os.listdir()
    arrange_files(files, ".jpg")