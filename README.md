# Taiwan-Lottery-Crawler

A Python crawler for downloading draw results and prize information from
[Taiwan Lottery](https://www.taiwanlottery.com/).

Supported games: 威力彩 (Super Lotto), 大樂透 (Lotto 6/49)

## Installation

```bash
git clone https://github.com/sherlock0521/Taiwan-Lottery-Crawler.git
cd Taiwan-Lottery-Crawler
pip install requests pandas
```

## Usage

```python
from twlottery.lotto import get_lotto

df = get_lotto("大樂透", "2026-10", "2026-12")
print(df.head(10))
```

### `get_lotto(lottery_type, start, end)`

| Parameter      | Type  | Description                         | Example     |
|----------------|-------|-------------------------------------|-------------|
| `lottery_type` | `str` | `"威力彩"` or `"大樂透"`             | `"大樂透"`  |
| `start`        | `str` | Start year-month (YYYY-MM)          | `"2026-10"` |
| `end`          | `str` | End year-month (YYYY-MM), inclusive | `"2026-12"` |

Returns a `pandas.DataFrame` with **one row per prize level per draw**:

| 期別 | 開獎日期 | 銷售金額 | 獎項 | 本期各獎項獎金總額 | 上期累積獎金總額 | 中獎注數 | 每注中獎獎金 |
|---|---|---|---|---|---|---|---|
| 115000111 | 2026-12-04 | 94605250 | 頭獎 | 22685906 | 62245306 | 0 | 0 |
| 115000111 | 2026-12-04 | 94605250 | 貳獎 | 1798273 | 0 | 3 | 599424 |

- 威力彩 has 10 prize levels per draw; 大樂透 has 8.
- - Data is available from 2007 (大樂透) and 2008 (威力彩) to the present.

## Project Structure

```
Taiwan-Lottery-Crawler/
├── twlottery/
│   └── lotto.py     # get_lotto
├── README.md
└── LICENSE
```

## Notes

- The function waits 1 second between requests. Downloading many years takes several minutes.
- The Taiwan Lottery API may block requests from outside Taiwan
  (e.g. Google Colab). Run it on a local machine with a Taiwan IP.

## Data Source

Data is provided by [Taiwan Lottery](https://www.taiwanlottery.com/).
Please follow its terms of use when using the data.

## License

MIT
