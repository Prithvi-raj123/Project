import nlpcloud

class API:

    def __init__(self):
        pass
    def sentiment_analysis(self,text):
        client = nlpcloud.Client("gpt-oss-120b", "6093da1d2ae4dc3d29052855a8c538d63c139ff8", gpu=True)
        return client.sentiment(text)

    def named_entity_recognition(self,text):
        client = nlpcloud.Client("en_core_web_lg", "6093da1d2ae4dc3d29052855a8c538d63c139ff8")
        return client.entities(text, searched_entity="person")

    def gs_analysis(self,text):
        client = nlpcloud.Client("finetuned-gpt-neox-20b", "6093da1d2ae4dc3d29052855a8c538d63c139ff8", True)
        return client.gs_correction(text)