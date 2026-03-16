from typing import Optional

class ApiUrlContainer:
    
    _urls: dict[str, str] = {}
    __freezed: bool = False
    
    def __init__(self, version: Optional[str] = None, url: Optional[str] = None):
        
        if not version:
            return
        
        if not url:
            raise ValueError("You cannot set an api version without a URL")
            
        self.set_url(version, url)
    
    def set_url(self, version: str, url: str):
        
        if not version:
            raise ValueError("You cannot set a url without an api version")
        
        if not url:
            raise ValueError("You cannot set an api url without an api version")
        
        if self.__freezed:
            raise Exception("Api Urls freezed!")
        
        self._urls[version] = url
    
    def get_url(self, version: str = "") -> str:
        
        if len(self._urls) == 1:
            return self._urls.get(list(self._urls.keys())[0]) # type: ignore
        
        return self._urls.get(version) # type: ignore

    def freeze(self):
        self.__freezed = True