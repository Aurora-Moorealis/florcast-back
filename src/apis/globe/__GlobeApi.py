from . import Api

class GlobeApi(Api):
    
    def __init__(self):
        # TODO: Hacer que en vez de que sea un ApiUrlContainer, que sea un dict de ApiUrl para que cada ApiUrl sea el que haga los requests
        super().__init__(
            {
                "v1": 'https://api.globe.gov/search/v1/'
            }
        )