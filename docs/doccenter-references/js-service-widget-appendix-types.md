[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-service-widget-appendix-types)

[]()[]()  
# 数据类型说明
 

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/a1naEEMDSYOg-ju06MHDVg/note_3.0-zh-cn.png) 
 
从API version 8 开始支持。后续版本如有新增内容，则采用上角标单独标记该内容的起始版本。
  

  
[]()[]()
#### 长度类型
 


 | 名称  | 类型定义  | 描述 
  
 | length  | string | number  | 
用于描述尺寸单位，输入为number类型时，使用px单位。输入为string类型时，需要显式指定像素单位，当前支持的像素单位有：
 
- px：逻辑尺寸单位。
 
- fp：字体尺寸单位，随系统字体大小设置发生变化，仅支持文本类组件设置相应的字体大小。
  
 
 | percentage  | string  | 百分比尺寸单位，如“50%”。 
  
 
 
  
[]()[]()
#### 颜色类型
 


 | 名称  | 类型定义  | 描述 
  
 | color  | string |颜色枚举  | 
用于描述颜色信息。
 
  字符串格式如下：
 
- 'rgb(255, 255, 255)'。
 
- 'rgba(255, 255, 255, 1.0)'。
 
- HEX格式：'#rrggbb'，'#aarrggbb'。
 
- 枚举格式：'black'，'white'。
 
JS脚本中不支持颜色枚举格式。
  
  
 
 
 表1 当前支持的颜色枚举
  


 | 枚举名称  | 对应颜色  | 颜色 
  
 | aliceblue  | #f0f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/U7t1oTNjQJSAWvH1xrQhug/zh-cn_image_0000002834387805.png) 
 
 | antiquewhite  | #faebd7  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/qPvv9f7UTCivBUYof281kg/zh-cn_image_0000002805988114.png) 
 
 | aqua  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/TKwxkMfuTFW3CGSJB654Mg/zh-cn_image_0000002834467805.png) 
 
 | aquamarine  | #7fffd4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/wHgfAa0YRO2vc8D8-iw1cg/zh-cn_image_0000002806148052.png) 
 
 | azure  | #f0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/O8gpv_mrS8-gDXEt_k622g/zh-cn_image_0000002834387807.png) 
 
 | beige  | #f5f5dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/iVuYJBygQ7qxppKLiCq4cg/zh-cn_image_0000002805988116.png) 
 
 | bisque  | #ffe4c4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/tdV5vxHLSQ-UzlTYzn3wSA/zh-cn_image_0000002834467807.png) 
 
 | black  | #000000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/1i_jC1cAR-u_RBQyUzOdig/zh-cn_image_0000002806148054.png) 
 
 | blanchedalmond  | #ffebcd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/kvGQ1ZUDS8CQhwt7GKlxdg/zh-cn_image_0000002834387809.png) 
 
 | blue  | #0000ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/gMD7vEU6R4ObvBeYj4gtjQ/zh-cn_image_0000002805988118.png) 
 
 | blueviolet  | #8a2be2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/p1pYzA-6SJC5XspYKBAmAQ/zh-cn_image_0000002834467809.png) 
 
 | brown  | #a52a2a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/tXFbwPiETlGAysb5Vb4O5g/zh-cn_image_0000002806148056.png) 
 
 | burlywood  | #deb887  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/gcF52aKzQIKH37jUNaH6KA/zh-cn_image_0000002834387811.png) 
 
 | cadetblue  | #5f9ea0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/L9VsLjjaQYuJdmNMn_MJOQ/zh-cn_image_0000002805988120.png) 
 
 | chartreuse  | #7fff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/2O8wwr6VQWSy7bp0lh67mw/zh-cn_image_0000002834467811.png) 
 
 | chocolate  | #d2691e  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/kbhRCkq8RSy9odIdPybH2w/zh-cn_image_0000002806148058.png) 
 
 | coral  | #ff7f50  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/snAiSlPSS1ahQARKlRP88g/zh-cn_image_0000002834387813.png) 
 
 | cornflowerblue  | #6495ed  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/KADATBHJRUC5uMZPyc5Vrw/zh-cn_image_0000002805988122.png) 
 
 | cornsilk  | #fff8dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/QSox5MbGQRazJnXLwq-q-A/zh-cn_image_0000002834467813.png) 
 
 | crimson  | #dc143c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/dmC6kK8iTp-oiHU9BLTUsg/zh-cn_image_0000002806148060.png) 
 
 | cyan  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/u-3jmtbmT1GAvQapbltJdQ/zh-cn_image_0000002834387815.png) 
 
 | darkblue  | #00008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/bUcqitLjSAO3opiI30k8uQ/zh-cn_image_0000002805988124.png) 
 
 | darkcyan  | #008b8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/V2_1p8YoRD-vouBHTt6fLw/zh-cn_image_0000002834467815.png) 
 
 | darkgoldenrod  | #b8860b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/kkSVB10DQ9CaELxcRRA6Uw/zh-cn_image_0000002806148062.png) 
 
 | darkgray  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/7hoBxS1aSQqg01iDSbTHqg/zh-cn_image_0000002834387817.png) 
 
 | darkgreen  | #006400  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/XZb9OSQIS3yNtenQHnCvBA/zh-cn_image_0000002805988126.png) 
 
 | darkgrey  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/Yakvkio8TRiWJUwErnRrpQ/zh-cn_image_0000002834467817.png) 
 
 | darkkhaki  | #bdb76b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/Oa4E_bwyRxeGIeh98wYyBQ/zh-cn_image_0000002806148064.png) 
 
 | darkmagenta  | #8b008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/rehyMj7bQbaT-qJPFMUTqg/zh-cn_image_0000002834387819.png) 
 
 | darkolivegreen  | #556b2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/j31YUXI6TPK8qDFKjVQpHw/zh-cn_image_0000002805988128.png) 
 
 | darkorange  | #ff8c00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/f0JXBFprQzSarvC4StXDFw/zh-cn_image_0000002834467819.png) 
 
 | darkorchid  | #9932cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/hi2He5WkQ5KT0FavAiF0QQ/zh-cn_image_0000002806148066.png) 
 
 | darkred  | #8b0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/OE6b2CnVQT6uQqVeq0Vmdg/zh-cn_image_0000002834387821.png) 
 
 | darksalmon  | #e9967a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/vzs4NsWXTiG9Z_treOzYHA/zh-cn_image_0000002805988130.png) 
 
 | darkseagreen  | #8fbc8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/v8Y5kpOhRCGp9QHKNSjtCA/zh-cn_image_0000002834467821.png) 
 
 | darkslateblue  | #483d8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/DcHVyWx7QGeu4OR4JxWOxA/zh-cn_image_0000002806148068.png) 
 
 | darkslategray  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/1mnjdB9PSD63UYAwyP5mhA/zh-cn_image_0000002834387823.png) 
 
 | darkslategrey  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/1yPeHUgfTgS0YooRunGdhA/zh-cn_image_0000002805988132.png) 
 
 | darkturquoise  | #00ced1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/bIg0-COJQcCxNX9TMGTK6g/zh-cn_image_0000002834467823.png) 
 
 | darkviolet  | #9400d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/hdluhJ_BRMm1ScIn3JWLcQ/zh-cn_image_0000002806148070.png) 
 
 | deeppink  | #ff1493  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/203Siag8QaGWBgOya4iT9g/zh-cn_image_0000002834387825.png) 
 
 | deepskyblue  | #00bfff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/LbIWY1PgQneBT-8mtwXdHQ/zh-cn_image_0000002805988134.png) 
 
 | dimgray  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/mV88goZqSPKOV4nJWxlF6g/zh-cn_image_0000002834467825.png) 
 
 | dimgrey  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/XbIc3ZqOQ_-Sb6l6-6nNvA/zh-cn_image_0000002806148072.png) 
 
 | dodgerblue  | #1e90ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/GVWlc6LmSCWGVbnkWOQDww/zh-cn_image_0000002834387827.png) 
 
 | firebrick  | #b22222  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/HnUL6K9JRT2y9pQ6j_mW1Q/zh-cn_image_0000002805988136.png) 
 
 | floralwhite  | #fffaf0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/EtwQSyKbRnmVEJ4Dyc5eYg/zh-cn_image_0000002834467827.png) 
 
 | forestgreen  | #228b22  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/VWn_7L7sTaezNSB2IMxxNw/zh-cn_image_0000002806148074.png) 
 
 | fuchsia  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/i5XlP2_cQG6CKjdE1G7laQ/zh-cn_image_0000002834387829.png) 
 
 | gainsboro  | #dcdcdc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/rl0kjwDkSqGb0L37d2gOUw/zh-cn_image_0000002805988138.png) 
 
 | ghostwhite  | #f8f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/Wmb0FuozRd2uNeL-umU9bA/zh-cn_image_0000002834467829.png) 
 
 | gold  | #ffd700  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/RFUpE-nrRV-_DVXI1hbePg/zh-cn_image_0000002806148076.png) 
 
 | goldenrod  | #daa520  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/zTIO456vR1iMCGDWPclvUw/zh-cn_image_0000002834387831.png) 
 
 | gray  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/yh-mpjCnTW2-g9muPTsObQ/zh-cn_image_0000002805988140.png) 
 
 | green  | #008000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/S-4b3n9bTjKibmvoyJVvsA/zh-cn_image_0000002834467831.png) 
 
 | greenyellow  | #adff2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/ajWdq9vTRaS9ccJORb2zUQ/zh-cn_image_0000002806148078.png) 
 
 | grey  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/eu-YyCdoSJmZ3KbR0gb0kw/zh-cn_image_0000002834387833.png) 
 
 | honeydew  | #f0fff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/9KuZniHlTuCDu5CNN0l6Vw/zh-cn_image_0000002805988142.png) 
 
 | hotpink  | #ff69b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/sVME1vq2Re-2Y4G_vApEug/zh-cn_image_0000002834467833.png) 
 
 | indianred  | #cd5c5c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/IQarfBcxTl6x8FMfQGXwJQ/zh-cn_image_0000002806148080.png) 
 
 | indigo  | #4b0082  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/Mqep6-cwQlmeiCG5skPeUA/zh-cn_image_0000002834387835.png) 
 
 | ivory  | #fffff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/NGc6babJRfWSi_3YsdpeHA/zh-cn_image_0000002805988144.png) 
 
 | khaki  | #f0e68c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/rYo06L6PTSOhzOkHnKSrkw/zh-cn_image_0000002834467835.png) 
 
 | lavender  | #e6e6fa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/BDFQGfEQQI-n1zTxIa0o_g/zh-cn_image_0000002806148082.png) 
 
 | lavenderblush  | #fff0f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/90E55hB9S1y6CNF67HEAhA/zh-cn_image_0000002834387837.png) 
 
 | lawngreen  | #7cfc00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/u22JtjCOSYib_ZG1b7u5NQ/zh-cn_image_0000002805988146.png) 
 
 | lemonchiffon  | #fffacd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/cyjIJJ0xRAyPhxljYYIrYw/zh-cn_image_0000002834467837.png) 
 
 | lightblue  | #add8e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/OrdvSQF6Q5SsTYKVdysVKw/zh-cn_image_0000002806148084.png) 
 
 | lightcoral  | #f08080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/nnKtVZLJSTuf-DiTVX9Duw/zh-cn_image_0000002834387839.png) 
 
 | lightcyan  | #e0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/gqBViqRxTFSRJm0G8g1KfQ/zh-cn_image_0000002805988148.png) 
 
 | lightgoldenrodyellow  | #fafad2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/GFuRaAgLRXusEsUrXnk3nA/zh-cn_image_0000002834467839.png) 
 
 | lightgray  | #d3d3d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/UTMdDj10Qri1O5j93f8PoA/zh-cn_image_0000002806148086.png) 
 
 | lightgreen  | #90ee90  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/ingn06HDRgO0W9CKjFtLIg/zh-cn_image_0000002834387841.png) 
 
 | lightpink  | #ffb6c1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/ugmzXr8bS9qaP9Nu1FwTUg/zh-cn_image_0000002805988150.png) 
 
 | lightsalmon  | #ffa07a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/fVI-qJ6fQO2x6AMwDJ4Khg/zh-cn_image_0000002834467841.png) 
 
 | lightseagreen  | #20b2aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/tRI0J1VNRVugA2Z55knVwA/zh-cn_image_0000002806148088.png) 
 
 | lightskyblue  | #87cefa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/DRJ9NFg9T3uxqABCjjpbDw/zh-cn_image_0000002834387843.png) 
 
 | lightslategray  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/74ZUdttgR8u_GVeIbum_sA/zh-cn_image_0000002805988152.png) 
 
 | lightslategrey  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/jai1-CuESj-t_72Fd3UXPQ/zh-cn_image_0000002834467843.png) 
 
 | lightsteelblue  | #b0c4de  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/TV8WQi2GQReUvnSHA2XiVw/zh-cn_image_0000002806148090.png) 
 
 | lightyellow  | #ffffe0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/gQNX3zUzTKaLp3FY8ahU6Q/zh-cn_image_0000002834387845.png) 
 
 | lime  | #00ff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/hFEyxeVoSmibkh1qm-xOxg/zh-cn_image_0000002805988154.png) 
 
 | limegreen  | #32cd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/M9oklLH5Sj-NB8glras4Fw/zh-cn_image_0000002834467845.png) 
 
 | linen  | #faf0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/tscu-Ix0SnepU2PwPQKifw/zh-cn_image_0000002806148092.png) 
 
 | magenta  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/sDeW_YQhTgqe3yR46J_xaA/zh-cn_image_0000002834387847.png) 
 
 | maroon  | #800000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/hmo8mDrQSRCmVzTtf99wOw/zh-cn_image_0000002805988156.png) 
 
 | mediumaquamarine  | #66cdaa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/G-uUvjnNQXy3u9sjSx2uEA/zh-cn_image_0000002834467847.png) 
 
 | mediumblue  | #0000cd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/nOCvnvC_QyCKxxq0StKXzw/zh-cn_image_0000002806148094.png) 
 
 | mediumorchid  | #ba55d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/kaTW4kSbT9mUxFumkXy0yw/zh-cn_image_0000002834387849.png) 
 
 | mediumpurple  | #9370db  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/HE-UnN-6QZizy_6QIxBRsQ/zh-cn_image_0000002805988158.png) 
 
 | mediumseagreen  | #3cb371  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/rTiM3TlMTw--NjOhwXD7SA/zh-cn_image_0000002834467849.png) 
 
 | mediumslateblue  | #7b68ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/9cyE0ezcSFe19UwILX38lg/zh-cn_image_0000002806148096.png) 
 
 | mediumspringgreen  | #00fa9a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/I5FZhQA7TvOPkU0fX2nIhQ/zh-cn_image_0000002834387851.png) 
 
 | mediumturquoise  | #48d1cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/JT_YuCDnRi2VE0ieGaxYaQ/zh-cn_image_0000002805988160.png) 
 
 | mediumvioletred  | #c71585  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/3QLK5JC8SVSRdu_0HHI6Fw/zh-cn_image_0000002834467851.png) 
 
 | midnightblue  | #191970  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/gj04HEwaRfiqsDI7KC-X3w/zh-cn_image_0000002806148098.png) 
 
 | mintcream  | #f5fffa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/Ysx9zPtzTiKD7_TQIyjAfQ/zh-cn_image_0000002834387853.png) 
 
 | mistyrose  | #ffe4e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/dsWXu0iZREGx4fwSpoV5rg/zh-cn_image_0000002805988162.png) 
 
 | moccasin  | #ffe4b5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/b3I6CNujRGW2PlS9DsZtYg/zh-cn_image_0000002834467853.png) 
 
 | navajowhite  | #ffdead  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/aJDoLuzcRUu-L_sYKdsPyA/zh-cn_image_0000002806148100.png) 
 
 | navy  | #000080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/7lq_5QmtTuW9lM-rEc_BCA/zh-cn_image_0000002834387855.png) 
 
 | oldlace  | #fdf5e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/svInERbGRv2yDoPVMkka3A/zh-cn_image_0000002805988164.png) 
 
 | olive  | #808000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/34A3kSEmSnqXVh6H8HfWkg/zh-cn_image_0000002834467855.png) 
 
 | olivedrab  | #6b8e23  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/4ZPFAux_RIiH4qposfLjPg/zh-cn_image_0000002806148102.png) 
 
 | orange  | #ffa500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/xEPlfriBQx-IpP5MEVLiRg/zh-cn_image_0000002834387857.png) 
 
 | orangered  | #ff4500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/cG39NqISQG6YPbSGeY33Bw/zh-cn_image_0000002805988166.png) 
 
 | orchid  | #da70d6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/xRQnsKk1S9-UVqNRUrxrsA/zh-cn_image_0000002834467857.png) 
 
 | palegoldenrod  | #eee8aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/OEyDOqzIQNaUc_y1uYYMAQ/zh-cn_image_0000002806148104.png) 
 
 | palegreen  | #98fb98  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/bNt9O2_zSuGuskRN93hI2g/zh-cn_image_0000002834387859.png) 
 
 | paleturquoise  | #afeeee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/M5KTinKHTXC3rVgwVTLVZA/zh-cn_image_0000002805988168.png) 
 
 | palevioletred  | #db7093  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/7iXQV4bTQxWp6j0Wgz81VA/zh-cn_image_0000002834467859.png) 
 
 | papayawhip  | #ffefd5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/jGB30c3cQqOw8aqRSuvQKw/zh-cn_image_0000002806148106.png) 
 
 | peachpuff  | #ffdab9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/2BpYIqXcTUe3efIS1DgAag/zh-cn_image_0000002834387861.png) 
 
 | peru  | #cd853f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/eOZY-kF2RoSabnGPeJtp5w/zh-cn_image_0000002805988170.png) 
 
 | pink  | #ffc0cb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/xX-9JnyVTcqtKncQSQQBBQ/zh-cn_image_0000002834467861.png) 
 
 | plum  | #dda0dd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/FrmI6fjtSyqRWXH8Mo2uNw/zh-cn_image_0000002806148108.png) 
 
 | powderblue  | #b0e0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/nOaHq2RvSHq0fnRjvzJudA/zh-cn_image_0000002834387863.png) 
 
 | purple  | #800080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/pYszcOsuTsSIx_hHBgol-w/zh-cn_image_0000002805988172.png) 
 
 | rebeccapurple  | #663399  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/H5niQRJ6Q0OWm6OTX8HGog/zh-cn_image_0000002834467863.png) 
 
 | red  | #ff0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/tsGkvYVhSKWg8QV4h5bI3g/zh-cn_image_0000002806148110.png) 
 
 | rosybrown  | #bc8f8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/uKVo-5A7SoGuujJZ30RwXg/zh-cn_image_0000002834387865.png) 
 
 | royalblue  | #4169e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/zELhGI-aS5y8C3IMw0z0MQ/zh-cn_image_0000002805988174.png) 
 
 | saddlebrown  | #8b4513  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/qvrq3OJTQ_OMDUdopSPPoA/zh-cn_image_0000002834467865.png) 
 
 | salmon  | #fa8072  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/Mq6cLlzBTDOAvdAs4YQmZg/zh-cn_image_0000002806148112.png) 
 
 | sandybrown  | #f4a460  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/5OTyxj6wRbOvl0k5iFLTZw/zh-cn_image_0000002834387867.png) 
 
 | seagreen  | #2e8b57  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/aV0zYm_tR96sISDuFnbeyQ/zh-cn_image_0000002805988176.png) 
 
 | seashell  | #fff5ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/WVaRTIUYTceLzK89p4ZPWA/zh-cn_image_0000002834467867.png) 
 
 | sienna  | #a0522d  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/D2PvGg4RR0GzoPxeikwhFw/zh-cn_image_0000002806148114.png) 
 
 | silver  | #c0c0c0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/Fkq3aSbeS9COMhEGLM7tsg/zh-cn_image_0000002834387869.png) 
 
 | skyblue  | #87ceeb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/KXeWXZ4uT6uwEmHLVq2aqQ/zh-cn_image_0000002805988178.png) 
 
 | slateblue  | #6a5acd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/Gosyc9E_SV-dSOfSEJ0Xhg/zh-cn_image_0000002834467869.png) 
 
 | slategray  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/fmbk3daTQaCZI65DYojkTg/zh-cn_image_0000002806148116.png) 
 
 | slategrey  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/8up58hblQ7OUApnKRyA6zg/zh-cn_image_0000002806148116.png) 
 
 | snow  | #fffafa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/JnD5uKSpR-OWWestzgeEPQ/zh-cn_image_0000002834387871.png) 
 
 | springgreen  | #00ff7f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/HSPiDiewQEilQ2sMf5n0TQ/zh-cn_image_0000002805988180.png) 
 
 | steelblue  | #4682b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/ohpbJiaVR6aX13i-k_dfuQ/zh-cn_image_0000002834467871.png) 
 
 | tan  | #d2b48c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/RcjKia1jTYqMUnzXRALI-g/zh-cn_image_0000002806148118.png) 
 
 | teal  | #008080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/AD7XkUnHR1q8Bldw9Al5vA/zh-cn_image_0000002834387873.png) 
 
 | thistle  | #d8bfd8  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/Wj3-GR1jShmH_LsCZ-6yeQ/zh-cn_image_0000002805988182.png) 
 
 | tomato  | #ff6347  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/ZVt38MHuTcGOZHwwPZWglA/zh-cn_image_0000002834467873.png) 
 
 | turquoise  | #40e0d0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/QX51t8KNQVqirlnqzzCYfw/zh-cn_image_0000002806148120.png) 
 
 | violet  | #ee82ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/e6s0VtnbQOyaqbC8jRhAGw/zh-cn_image_0000002834387875.png) 
 
 | wheat  | #f5deb3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/qdmfOXKhSZ6mz22Nl3SfWw/zh-cn_image_0000002805988184.png) 
 
 | white  | #ffffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/xBYY7-_uTzSaHpg5DTrkbQ/zh-cn_image_0000002834467875.png) 
 
 | whitesmoke  | #f5f5f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/Ea0rp8uDQ8uUapXZekFo3Q/zh-cn_image_0000002806148122.png) 
 
 | yellow  | #ffff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/9SSP6oK_Q422bSIo3Sn_Ag/zh-cn_image_0000002834387877.png) 
 
 | yellowgreen  | #9acd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/WN8zroiCSSKtfu8hMJVw3Q/zh-cn_image_0000002805988186.png)
