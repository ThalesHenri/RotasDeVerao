import datetime
from typing import Optional

import requests


class TabuaMareService:
    def _get_daytime(self) -> str:
        """
        Retorna o horário atual no formato 'HH:MM'.
        :return: String com o horário atual.
        """
        now = datetime.datetime.now()
        return now.strftime("%H:%M")
        
    def get_tabua_mare(self, target_date: Optional[datetime.date] = None) -> dict:
        """
        Obtém a tábua da maré para uma data e local específicos.
        :return: Dicionário com os dados da tábua da maré.
        """
        HDRS = {
            "Authorization": "Bearer tm_p9FRCFaNfmFOjW7_RxQSqSdletzAYqYReafRbB7zzU8",
            "Content-Type": "application/json",
        }
        target_date = target_date or datetime.date.today()
        porto = "pb01"  # Porto de Cabedelo

        url = f"https://tabuamare.api.br/api/v2/tabua-mare/{porto}/{target_date.month}/{target_date.day}"
        try:
            response = requests.get(
                url,
                headers=HDRS,
                params={"year": target_date.year},
                timeout=(5, 15),
            )
        except requests.RequestException as exc:
            return {"error": "Falha de conexão", "detail": str(exc)}

        if response.status_code == 200:
            return response.json()
        return {"error": f"Falha HTTP {response.status_code}", "detail": response.text}
    

if __name__ == "__main__":
    import json

    resultado = TabuaMareService().get_tabua_mare()
    print(json.dumps(resultado, indent=4, ensure_ascii=False))
    
# Api key Marcus tm_p9FRCFaNfmFOjW7_RxQSqSdletzAYqYReafRbB7zzU8