import requests


class webmani:

    def __init__(self):
        self.__base_url = 'http://api.webmania.com'
        self.__headers = {
            'content-type': 'aplication/json',
            'authorization': 'seu token'
        }
        self.__env = 2

    def send_nfs(self, nfs_info):
        payload = {
            'ambiente': self.__env,
            'rps': [nfs_info]
        }
        response = requests.post(
            url=self.__base_url,
            headers=self.__headers,
            json=payload
        )
        return response.json()

    def get_nfs(self, nfs_id):
        response = requests.get(
            url=self.__base_url,
            headers=self.__headers,
        )
        return response.json()

    def download_nfs_pdf(self, nfs_id, folder):
        nfs = self.get_nfs(nfs_id=nfs_id)
        pdf_url = nfs.get('pdf_nfse')
        pdf_response = requests.get(
            url=pdf_url
        )
        pdf_path = f'{folder}/nfs_{nfs_id}.pdf'
        with open(pdf_path, 'wb') as pdf_file:
            pdf_file.write(pdf_response.content)
        
        return pdf_path
