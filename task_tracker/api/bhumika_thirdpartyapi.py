def backoffice_check(*args, **kwargs):
    import requests
    from bs4 import BeautifulSoup
    from urllib.parse import unquote

    token_url = "https://zt.bhumikatrade.com/ekycServices.asmx?op=GetToken"

    token_payload = """<?xml version="1.0" encoding="utf-8"?>
    <soap12:Envelope xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
                     xmlns:xsd="http://www.w3.org/2001/XMLSchema"
                     xmlns:soap12="http://www.w3.org/2003/05/soap-envelope">
      <soap12:Body>
        <GetToken xmlns="http://tempuri.org/">
          <userid>rising</userid>
          <password>Bhumika#4321</password>
        </GetToken>
      </soap12:Body>
    </soap12:Envelope>"""

    headers = {"Content-Type": "text/xml"}

    token_response = requests.post(token_url, headers=headers, data=token_payload)
    token_response.raise_for_status()

    token_soup = BeautifulSoup(token_response.text, "xml")
    token_tag = token_soup.find("GetTokenResult")

    if not token_tag or not token_tag.text:
        print('false')

    token = token_tag.text.strip()

    mobile = "8511421168"

    url = "https://zt.bhumikatrade.com/ekycServices.asmx?op=DataVerify"

    payload = f"""<?xml version="1.0" encoding="utf-8"?>
    <soap:Envelope xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
                   xmlns:xsd="http://www.w3.org/2001/XMLSchema"
                   xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
      <soap:Body>
        <DataVerify xmlns="http://tempuri.org/">
          <Token>{token}</Token>
          <InputType>MOBILE</InputType>
          <InputData>{mobile}</InputData>
        </DataVerify>
      </soap:Body>
    </soap:Envelope>"""

    response = requests.post(url, headers=headers, data=payload)
    print(response.text)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "xml")
    result_tag = soup.find("DataVerifyResult")

    if not result_tag or not result_tag.text:
        print('false')

    result = unquote(result_tag.text).replace('"', '').strip()
    print("Bhumika DataVerify result ::", result)

    if result == "Mobile Found":
        print('true')

    print('false')



backoffice_check()