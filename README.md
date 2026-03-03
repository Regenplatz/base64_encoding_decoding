# Encode & Decode Datasets

[![Python][python-shield]][python-url]
[![PowerQuery][power-query-shield]][power-query-url]
[![PowerBI][power-bi-shield]][power-bi-url]



<a id="readme-top"></a>

<!-- TABLE OF CONTENTS -->
<details>
  <summary>Table of Contents</summary>
  <ol>
    <li><a href="#background">Background</a></li>  
    <li><a href="#how-to">How To</a></li> 
    <ul>
        <li><a href="#import-static-data-in-power-bi">Import Static Data in Power BI</a></li>
        <li><a href="#identify-data">Identify Data</a></li>
    </ul>
  </ol>
</details>

<br>


<!-- ABOUT THE PROJECT -->
## Background

In case you are e.g. working with PowerBI, you might import *Static Data* tables directly within the *Query Editor*. Thus, there won't be any 
need to set up a *Data Flow* or *Lakehouse* for those data tables.

<p align="right">(<a href="#readme-top">back to top</a>)</p>


## How To

For demonstration purpose, I set up an *Excel File* with example data:
[example_data.xlsx](data/example_data.xlsx)

For **Encoding** and **Decoding**, functions are used that you can find in
[encode_and_decode.py](src/encode_and_decode.py).

<p align="right">(<a href="#readme-top">back to top</a>)</p>


### Import Static Data in Power BI
`Encode`

If you want to import data that is base64 encoded and compressed, then
you could 
1) load your original data as a pandas Dataframe and 
2) run function **encode_base64_with_compression** in [encode_and_decode.py](src/encode_and_decode.py). 
3) The resulting string can then be used in the [import statement](src/import_data_in_powerbi.m) in 
*PowerBI's Query Editor*. Note that you might need to adapt the column headers in the Power Query Import Statement. Make sure, that the column data types are set accordingly.

<p align="right">(<a href="#readme-top">back to top</a>)</p>


### Identify Data
`Decode`

If you come across a PowerBI dataset, which already contains an import of 
base64 encoded and compressed data, you might view it within PowerBI itself.

Or you take the string of the PowerBI's Query Editor and use it with 
function **decode_base64_with_compression** in [encode_and_decode.py](src/encode_and_decode.py).

Be aware that you can create tables directly within PowerBI - which is cumbersome.
for bigger tables.
When you create a table in PowerBI this way, PowerBI automatically encodes and compresses it.

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- MARKDOWN LINKS & IMAGES -->
<!-- https://www.markdownguide.org/basic-syntax/#reference-style-links -->
[python-shield]: https://img.shields.io/badge/python-3.12-FFDC50?logo=python&logoColor=FFDC50
[python-url]: https://www.python.org/
[power-query-shield]: https://img.shields.io/badge/PowerQuery-5EA6EA
[power-query-url]: https://learn.microsoft.com/en-us/powerquery-m/binary-fromtext
[power-bi-shield]: https://img.shields.io/badge/PowerBI-D2A53B
[power-bi-url]: https://www.microsoft.com/de-de/power-platform/products/power-bi?market=de
