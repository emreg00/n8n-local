def main():
    url = "https://ctan.math.illinois.edu/graphics/pgf/contrib/coffeestains/coffeestains-en.pdf" 
    file_name = "./workflow_scratch/{}".format(url.split("/")[-1])
    #response = retrieve_pdf_text(url, file_name)
    file_name = "../data/test.json"
    response = prettify_json(file_name)
    print(response)

def prettify_json(file_name):
    import json
    data = json.loads(open(file_name).read())
    for item in data:
        parsed = item["output"]
        item["data"] = json.dumps(parsed, indent=4) 
        print(item["data"])
    return data

def retrieve_pdf_text(url, file_name):
    #if "url" in _item["json"]:
    import requests
    query_params = {"downloadformat": "pdf"}
    #url = _item["json"]["url"]
    #file_name = "/tmp/workflow_scratch/{}".format(url.split("/")[-1])
    response = requests.get(url, params=query_params) 
    with open(file_name, mode="wb") as file:
        file.write(response.content)
    from pypdf import PdfReader
    reader = PdfReader(file_name)
    text = ""
    for i in range(len(reader.pages)):
        text += reader.pages[i].extract_text()
    return { "data": text }

if __name__=="__main__":
  main()