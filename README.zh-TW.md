# PyDFTWatermark

一個使用 Python 與 OpenCV 模組編寫，在圖片的傅立葉轉換圖層上加入隱藏浮水印的程式。比起傳統浮水印有著更好的隱蔽與防止被破壞的特性。

## 安裝

你可以使用下列指令取得完整程式碼及測試圖片：
```bash
git https://github.com/OwOb/PyDFTWatermark
cd PyDFTWatermark
```
在執行程式前，你需要先安裝 Python 與 OpenCV 模組。
你可以到[這裡](https://www.python.org/downloads/)安裝 Python，並使用 `pip` 指令安裝 OpenCV 模組。
```bash
pip install opencv-python
```

## 用法與參數
安裝完成之後，即可使用 Python 執行程式碼，具體使用方式如下：
```bash
python PyDFTWatermark.py [-h] [-cs CS] [-ch [0, 1, 2]] [-t TEXT] [-p X(,Y)] [-s [1-100]] [-th [1-10]] [-b [0-15]] [-d [8, 16, 32, 64]] [-q [0-100]] ACTION INPUT OUTPUT
```

### 固定參數
```
ACTION        選擇執行操作，必須是 add 或 check
INPUT         輸入圖片的路徑
OUTPUT        輸出圖片的路徑
```
### 選項參數
```
-h, --help                          顯示幫助訊息
-cs, --color-space CS               選擇色彩空間，如果輸入圖片是灰階則無視此選項，必須
                                    是 RGB、HSV、HLS、YCrCb、YUV 或 XYZ 之一。（預
                                    設：YCrCb）
-ch, --channel [0, 1, 2]            選擇圖片的圖層以加入或查看浮水印，如果輸入圖片是灰
                                    階（單圖層）圖片則無視此選項，必須是 0、1、2 之一。
                                    （預設：1）
-t, --text TEXT                     浮水印的文字，如果操作是 check 則無視此選項。（預
                                    設："PyDFTWatermark"）
-p, --text-position X(,Y)           浮水印位置距離圖片中心的百分比。數值越小越靠近中
                                    心，必須是 0 到 100 之間的值，如果操作是 check 則
                                    無視此選項。注意：過大或過小的數值可能會超出圖片邊
                                    界。（預設：80,80）
-s, --text-scale [1-100]            浮水印文字的大小，數值越大文字越大，必須是 0 到
                                    100 之間的值，如果操作是 check 則無視此選項。注
                                    意：該數值的單位不是像素。注意：數值過大可能會超出
                                    影像邊界，數值過小可能導致文字不可見。（預設：10）
-th, --text-thickness [1-10]        浮水印文字的粗細，數值越大文字越粗。必須是 0 到
                                    100 之間的值，如果操作是 check 則無視此選項。注
                                    意：該數值的單位不是像素。注意：數值過大可能導致文
                                    字不可辨認，數值過小可能導致文字不可見。（預設：2）
-b, --text-brightness [0-15]        水印文字的亮度，數值越大文字越亮，必須是 0 到 15
                                    之間的值，如果操作是 check 則無視此選項。（預設：5）
-d, --output-depth [8, 16, 32, 64]  輸出圖片的深度（以位元為單位），如果圖片的格式不支援
                                    該深度，則會尋找合適的值作為代替，必須是 8、16、32
                                    、64 之一。（預設：8）
-q, --jpeg-quality [0-100]          JPEG 輸出圖片的品質，數值越高品質越好，必須是 0
                                    到 100 之間的值，如果輸出圖片格式並非 JPEG 則無視
                                    此選項。（預設：95）
```

## 範例
```bash
python PyDFTWatermark.py add "input.png" "output.png"
python PyDFTWatermark.py check "output.png" "watermark.png"
```

### 範例 1 - (SSIM: 0.99991246)
<table align="center">
  <tr align="center">
    <td><b>輸入圖片</b></td>
    <td><b>輸出圖片</b></td>
    <td><b>浮水印圖層</b></td>
  </tr>
  <tr>
    <td><img src="images/pexels-photo-60628-input.png"></td>
    <td><img src="images/pexels-photo-60628-output.png"></td>
    <td><img src="images/pexels-photo-60628-watermark.png"></td>
  </tr>
</table>

### 範例 2 - (SSIM: 0.99976017)
<table align="center">
  <tr align="center">
    <td><b>輸入圖片</b></td>
    <td><b>輸出圖片</b></td>
    <td><b>浮水印圖層</b></td>
  </tr>
  <tr>
    <td><img src="images/pexels-photo-2662116-input.png"></td>
    <td><img src="images/pexels-photo-2662116-output.png"></td>
    <td><img src="images/pexels-photo-2662116-watermark.png"></td>
  </tr>
</table>

### 範例 3 - (SSIM: 0.99975972)
<table align="center">
  <tr align="center">
    <td><b>輸入圖片</b></td>
    <td><b>輸出圖片</b></td>
    <td><b>浮水印圖層</b></td>
  </tr>
  <tr>
    <td><img src="images/pexels-photo-12857252-input.png"></td>
    <td><img src="images/pexels-photo-12857252-output.png"></td>
    <td><img src="images/pexels-photo-12857252-watermark.png"></td>
  </tr>
</table>
