ALLOWED_EXTENSTIONS={"pdf","docx","txt","md"}
MAX_FILE_SIZE= 25*1024*1024


class UploadValidationError(Exception):
    pass


def get_extension(filename:str):
    if "."  not in filename:
        return ""
    
    last_part = filename.rsplit(".", maxsplit=1)[-1]
    return last_part


def validate_upload(filename:str,content:bytes):
    extension = get_extension(filename)

    if extension not in ALLOWED_EXTENSTIONS:
        raise UploadValidationError("Extension is not Supported!")
    
    if len(content) == 0:
        raise UploadValidationError("File is empty")    

    if len(content) > MAX_FILE_SIZE:
        raise UploadValidationError("File is Larger than 25 MB.")  

    if extension is "pdf" and not content.startswith(b"%PDF"):
        raise UploadValidationError("Please check again the extention of your file!") 
    
    if extension is "docx" and not content.startswith(b"PK\x03\x04"): 
        raise UploadValidationError("Please check again the extention of your file!") 

    if extension in {"txt", "md"}:
        if b"\x00" in content:
            raise UploadValidationError(filename, "contains null bytes.")
        try:
            content.decode("utf-8")
        except UnicodeDecodeError as err:
            raise UploadValidationError(filename, "content is not valid UTF-8.") from err

    return extension