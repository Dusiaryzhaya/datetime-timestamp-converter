from datetime import datetime

def datetime_to_timestamp(date_str):
    """
    Принимает строку вида '15.10.2025 18:47:15.401'
    Возвращает UNIX timestamp (в секундах с долями)
    """
    dt = datetime.strptime(date_str, "%d.%m.%Y %H:%M:%S.%f")
    return dt.timestamp()


def timestamp_to_datetime(ts):
    """
    Принимает timestamp (int или float)
    Возвращает строку даты в формате 'ДД.ММ.ГГГГ ЧЧ:ММ:СС.мс'
    """
    dt = datetime.fromtimestamp(float(ts))
    return dt.strftime("%d.%m.%Y %H:%M:%S.%f")[:-3]  # округляем до миллисекунд


# === Примеры ===
date_str = "15.10.2025 19:40:33.164"
ts = datetime_to_timestamp(date_str)
print("Исходная дата:", date_str)
print("→ В таймстамп:", ts)

back = timestamp_to_datetime(ts)
print("→ Обратно в дату:", back)
