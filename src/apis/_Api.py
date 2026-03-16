from typing import Any, Literal

from .  import ApiUrlContainer
from abc import ABC

from http import HTTPMethod
import requests
from requests import Response
from pydantic import JsonValue
import json

class Api(ABC):
    
    _urls: ApiUrlContainer = ApiUrlContainer()

    def __init__(self, urls: dict[str, str]):
        
        for version, url in urls.items():
            self._urls.set_url(version, url)
        
        self._urls.freeze()
        
    
    def __get_full_url(self, version: str, endpoint: str) -> str:
        return f'{self._urls.get_url(version)}{endpoint}'
    
    def __getitem__(self, version: str):
        return self._urls.get_url(version)
    
    def request(
        self,
        method: HTTPMethod,
        version: str,
        endpoint: str,
        params: JsonValue = {},
        headers: JsonValue = {},
        body: JsonValue = {}
    ) -> Response:
        return requests.request(
            method.value,
            self.__get_full_url(version, endpoint),
            params=params, # type: ignore
            data=body, # type: ignore
            headers=headers # type: ignore
        )
    
    def request_json(
        self,
        method: HTTPMethod,
        version: str,
        endpoint: str,
        params: JsonValue = {},
        headers: JsonValue = {},
        body: JsonValue = {}
    ) -> JsonValue:
        return json.loads(
            requests.request(
                method.value,
                self.__get_full_url(version, endpoint),
                params=params, # type: ignore
                data=body, # type: ignore
                headers=headers # type: ignore
            )
        )
    
    # @staticmethod
    # def request_json(method: str, url: str, endpoint: str, params: dict[str, Any] = {}, body: dict[str, Any] = {}) -> dict[str, Any]:
        
    #     data = requests.request(method, f'{url}{endpoint}', params=params, data=body).text
        
    #     print(data)
    #     return json.loads(data)
    
    # @staticmethod
    # def get(url: str, endpoint: str, params: dict[str, Any] = {}, headers: dict[str, Any] = {}, body: dict[str, Any] = {}):
    #     return requests.get(url=f'{url}{endpoint}', params=params, headers=headers, data=body).text
    
    # @staticmethod
    # def get_json(url: str, endpoint: str, params: dict[str, Any] = {}, body: dict[str, Any] = {}):
    #     return json.loads(Api.get(url, endpoint, params))