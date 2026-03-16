from src.apis import Api

class PerenualApi(Api):
    
    def __init__(self):
        # TODO: Hacer que en vez de que sea un ApiUrlContainer, que sea un dict de ApiUrl para que cada ApiUrl sea el que haga los requests
        super().__init__(
            {
                "v2": "https://perenual.com/api/v2/"
            }
        )