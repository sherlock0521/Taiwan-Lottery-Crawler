import time
import requests
import pandas as pd


LOTTO_CONFIG = {
    "威力彩": {
        "url": "https://api.taiwanlottery.com/TLCAPIWeB/Lottery/SuperLotto638Result",
        "res_key": "superLotto638Res",
        "prizes": {
            "super638JackpotAssign": "頭獎",
            "super638SecondAssign": "貳獎",
            "super638ThirdAssign": "參獎",
            "super638FourthAssign": "肆獎",
            "super638FifthAssign": "伍獎",
            "super638SixthAssign": "陸獎",
            "super638SeventhAssign": "柒獎",
            "super638EighthAssign": "捌獎",
            "super638NinthAssign": "玖獎",
            "super638NormalAssign": "普獎",
        },
    },
    "大樂透": {
        "url": "https://api.taiwanlottery.com/TLCAPIWeB/Lottery/Lotto649Result",
        "res_key": "lotto649Res",
        "prizes": {
            "jackpotAssign": "頭獎",
            "secondAssign": "貳獎",
            "thirdAssign": "參獎",
            "fourthAssign": "肆獎",
            "fifthAssign": "伍獎",
            "sixthAssign": "陸獎",
            "seventhAssign": "柒獎",
            "normalAssign": "普獎",
        },
    },
}


def get_lotto(lottery_type, start, end):
    """
    Download draw results and prize information from Taiwan Lottery.

    Parameters
    ----------
    lottery_type : str
        "威力彩" (Super Lotto) or "大樂透" (Lotto 6/49)
    start : str
        Start year-month, e.g. "2020-10"
    end : str
        End year-month, e.g. "2020-12"

    Returns
    -------
    pandas.DataFrame
        One row per prize level per draw.
    """
    if lottery_type not in LOTTO_CONFIG:
        raise ValueError(f"lottery_type must be one of {list(LOTTO_CONFIG)}")

    config = LOTTO_CONFIG[lottery_type]
    month_list = pd.date_range(start, end, freq="MS").strftime("%Y-%m").tolist()

    rows = []

    for month in month_list:
        params = {
            "period": "",
            "month": month,
            "endMonth": month,
            "pageNum": 1,
            "pageSize": 50,
        }
        response = requests.get(config["url"], params=params)
        data = response.json()

        content = data.get("content") or {}
        draws = content.get(config["res_key"]) or []

        for draw in draws:
            for key, name in config["prizes"].items():
                info = draw[key]
                rows.append({
                    "期別": draw["period"],
                    "開獎日期": draw["lotteryDate"][:10],
                    "銷售金額": draw["sellAmount"],
                    "獎項": name,
                    "本期各獎項獎金總額": info["prize"],
                    "上期累積獎金總額": info["lastPrize"],
                    "中獎注數": info["winnerCount"],
                    "每注中獎獎金": info["perPrize"],
                })

        print(f"{month} downloaded: {len(draws)} draws")
        time.sleep(1)

    if not rows:
        print("No data was downloaded.")
        return pd.DataFrame()

    df = pd.DataFrame(rows)
    df = df.sort_values("期別", kind="stable", ignore_index=True)
    return df
