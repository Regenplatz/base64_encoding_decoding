
import base64
import json
import zlib
import pandas as pd
from typing import List


def encode_base64_with_compression(df: pd.DataFrame, s_charset: str) -> str:
    """
    Encodes dataframe data using a base64 encoding scheme.
    Apply deflated compression.
    :param df: dataframe, containing data that should be encoded and compressed
    :param s_charset: character set, e.g. "utf-8"
    :return: compressed and encoded base64 string
    """
    s_list_of_rows = df.to_json(orient="values")
    bytes_l_encoded = s_list_of_rows.encode(s_charset)
    bytes_s_compressed = zlib.compress(bytes_l_encoded)[2:-4]
    bytes_s_base64 = base64.b64encode(bytes_s_compressed)
    s_base64 = bytes_s_base64.decode(s_charset)
    return s_base64


def decode_base64_with_compression(s_base64: str, s_charset: str, l_headers: List[str]) -> pd.DataFrame:
    """
    Decodes a base64 encoded string using a base64 encoding scheme.
    :param s_base64: compressed and encoded base64 string, which should be decompressed and decoded
        to the corresponding dataset.
    :param s_charset: character set, e.g. "utf-8"
    :param l_headers: list of column headers
    :return:
    """
    bytes_s_decoded = base64.b64decode(s_base64)
    bytes_l_uncompressed = zlib.decompress(bytes_s_decoded, -zlib.MAX_WBITS)   ## -zlib.MAX_WBITS for deflate mode
    s_list_of_rows = bytes_l_uncompressed.decode(s_charset)
    l_rows = json.loads(s_list_of_rows)
    df_decoded = pd.DataFrame(l_rows, columns=l_headers)
    return df_decoded


def main():

    s_filepath = "../data/example_data.xlsx"
    s_charset = "utf-8"

    ## load data
    df = pd.read_excel(s_filepath)
    l_headers = list(df.columns)

    ## encode data
    s_base64 = encode_base64_with_compression(df=df, s_charset=s_charset)
    print("----- s_base64 -------------------------------------\n", s_base64)

    ## decode data
    df_decoded = decode_base64_with_compression(s_base64=s_base64, s_charset=s_charset, l_headers=l_headers)
    print("\n----- df_decoded -----------------------------------\n", df_decoded)


if __name__ == "__main__":
    main()
