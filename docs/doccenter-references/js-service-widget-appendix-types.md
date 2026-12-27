[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-service-widget-appendix-types)

[]()[]()  
# 数据类型说明
 

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/mTC2IjQSR2mFuflgTOCGTQ/note_3.0-zh-cn.png) 
 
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
  
 | aliceblue  | #f0f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/Hnzr8TeeQPuWvOZRjsZ2FQ/zh-cn_image_0000002815740676.png) 
 
 | antiquewhite  | #faebd7  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/DEOpXwGVR0GCKa8LDApijw/zh-cn_image_0000002815580706.png) 
 
 | aqua  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/GQU71-M4Teqi0YjEd_UP9w/zh-cn_image_0000002843860447.png) 
 
 | aquamarine  | #7fffd4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/J-MRtu6ISMy_kbVtCkPRyg/zh-cn_image_0000002843780467.png) 
 
 | azure  | #f0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/uXnnpApyR2apHP8lH6S1DA/zh-cn_image_0000002815740678.png) 
 
 | beige  | #f5f5dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/kF0-O8duQ0m-3It7suBSwQ/zh-cn_image_0000002815580708.png) 
 
 | bisque  | #ffe4c4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/RmDLifABRcGJYAzU5_7mOw/zh-cn_image_0000002843860449.png) 
 
 | black  | #000000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/Le6hRA3LTkiM-f1V2vocsQ/zh-cn_image_0000002843780469.png) 
 
 | blanchedalmond  | #ffebcd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/DryzDF3-ToK464oNoVgP3Q/zh-cn_image_0000002815740680.png) 
 
 | blue  | #0000ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/Ly9C2yNmSBWS6oV3Csu7Nw/zh-cn_image_0000002815580710.png) 
 
 | blueviolet  | #8a2be2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/8tc0gt1KTPKv2Jk1_n7cYA/zh-cn_image_0000002843860451.png) 
 
 | brown  | #a52a2a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/2rbe10_kRJanKDhBAtf9PQ/zh-cn_image_0000002843780471.png) 
 
 | burlywood  | #deb887  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/OrY2H2A2R5GJ7qbPWJiwRw/zh-cn_image_0000002815740682.png) 
 
 | cadetblue  | #5f9ea0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/xRUYloL4QImUY2dJZi__1w/zh-cn_image_0000002815580712.png) 
 
 | chartreuse  | #7fff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/AiWH_gZ6QuG3m39bPtrbGQ/zh-cn_image_0000002843860453.png) 
 
 | chocolate  | #d2691e  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/ILpwm0dyRh2CpD99SUctNA/zh-cn_image_0000002843780473.png) 
 
 | coral  | #ff7f50  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/0X4jH0b-TRK-NwRNblYwQA/zh-cn_image_0000002815740684.png) 
 
 | cornflowerblue  | #6495ed  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/_xtTEM6jQQOEhG0N7sCddA/zh-cn_image_0000002815580714.png) 
 
 | cornsilk  | #fff8dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/2-OjjAXfQwmO3jh9pOQ_ag/zh-cn_image_0000002843860455.png) 
 
 | crimson  | #dc143c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/L-JkcJWBS6CFSuIeYZQRxA/zh-cn_image_0000002843780475.png) 
 
 | cyan  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/KdaVJu_GQWWUpV30wobxaw/zh-cn_image_0000002815740686.png) 
 
 | darkblue  | #00008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/1euj6l0vSQSl39T5ZhvTCw/zh-cn_image_0000002815580716.png) 
 
 | darkcyan  | #008b8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/g4kPvUznQwudKWgSqlYXFw/zh-cn_image_0000002843860457.png) 
 
 | darkgoldenrod  | #b8860b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/0wL7fK6qRXORN9TUOi_7og/zh-cn_image_0000002843780477.png) 
 
 | darkgray  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/AQXtkm3GR-mrY_bZRMs62w/zh-cn_image_0000002815740688.png) 
 
 | darkgreen  | #006400  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/1veYbCvjQpWmyWzGLHZ_IQ/zh-cn_image_0000002815580718.png) 
 
 | darkgrey  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/4hevEN9LQg279UyJPBM02g/zh-cn_image_0000002843860459.png) 
 
 | darkkhaki  | #bdb76b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/lfzB13hERtSovqLwfwQURg/zh-cn_image_0000002843780479.png) 
 
 | darkmagenta  | #8b008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/qMhkAaEnROuGTN_IcDUZCA/zh-cn_image_0000002815740690.png) 
 
 | darkolivegreen  | #556b2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/TAq5BM3LTWSq3DCyTO8ibA/zh-cn_image_0000002815580720.png) 
 
 | darkorange  | #ff8c00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/a5UCe4i_QVWG1P8MhJAgUw/zh-cn_image_0000002843860461.png) 
 
 | darkorchid  | #9932cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/u8NMBH_KTcCIpn3Ld6MmBQ/zh-cn_image_0000002843780481.png) 
 
 | darkred  | #8b0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/9H4O3LjSRES9nnFsknzTGA/zh-cn_image_0000002815740692.png) 
 
 | darksalmon  | #e9967a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/n3lsODO6SVm-zi_ORvmNig/zh-cn_image_0000002815580722.png) 
 
 | darkseagreen  | #8fbc8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/3w64e2TrQHejgF69qTk_zw/zh-cn_image_0000002843860463.png) 
 
 | darkslateblue  | #483d8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/g7iX0IE5Qn6vt1ETgUv4Dw/zh-cn_image_0000002843780483.png) 
 
 | darkslategray  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/fymqlzbGQ32Y1Hn66bfo2A/zh-cn_image_0000002815740694.png) 
 
 | darkslategrey  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/oHYuj1LJQTW3Usf_RxVNxA/zh-cn_image_0000002815580724.png) 
 
 | darkturquoise  | #00ced1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/7jN8-uxfQSWPceOAFR3dQA/zh-cn_image_0000002843860465.png) 
 
 | darkviolet  | #9400d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/VcJ85kpDTTyb8_AkbClLsA/zh-cn_image_0000002843780485.png) 
 
 | deeppink  | #ff1493  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/qxVVlexiQaiB4XwPDRvwDw/zh-cn_image_0000002815740696.png) 
 
 | deepskyblue  | #00bfff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/0q-89MU6SiirB1p4YuqD7g/zh-cn_image_0000002815580726.png) 
 
 | dimgray  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/zZU8zGkiS7-RNgjfPwhJWg/zh-cn_image_0000002843860467.png) 
 
 | dimgrey  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/4IJG_o45Sh2Ip763vp9Z1A/zh-cn_image_0000002843780487.png) 
 
 | dodgerblue  | #1e90ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/NGGmYQJ0TcOl5ndR1sSRzQ/zh-cn_image_0000002815740698.png) 
 
 | firebrick  | #b22222  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/s4v6A3yyR3CoTIEXnoCG7A/zh-cn_image_0000002815580728.png) 
 
 | floralwhite  | #fffaf0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/QXD1nYfdQH-T1UYl9i2HHw/zh-cn_image_0000002843860469.png) 
 
 | forestgreen  | #228b22  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/ec1fDpbnRGiv7jJCzKCHiQ/zh-cn_image_0000002843780489.png) 
 
 | fuchsia  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/Ic3yXDpPSjavCAs2U0_4vw/zh-cn_image_0000002815740700.png) 
 
 | gainsboro  | #dcdcdc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/UbsJZC8ZTGaJFbNVD4MYHA/zh-cn_image_0000002815580730.png) 
 
 | ghostwhite  | #f8f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/2Mwv4HYYSzuToApgFeH2vQ/zh-cn_image_0000002843860471.png) 
 
 | gold  | #ffd700  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/K5urNrv3SNSy79kXHZX6sg/zh-cn_image_0000002843780491.png) 
 
 | goldenrod  | #daa520  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/G6jY_JSzRGm4Lkw6_xD4Ng/zh-cn_image_0000002815740702.png) 
 
 | gray  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/AHxQpQKhQ_GJ-sGOs-3o9A/zh-cn_image_0000002815580732.png) 
 
 | green  | #008000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/qPL2NSNGT42gYMaesPP8ug/zh-cn_image_0000002843860473.png) 
 
 | greenyellow  | #adff2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/8p5uqrTMRH-8XVdx3yQFPA/zh-cn_image_0000002843780493.png) 
 
 | grey  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/J_IYNDDpQNuLbbtk3oYViw/zh-cn_image_0000002815740704.png) 
 
 | honeydew  | #f0fff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/Gqu-an5DQJ2jOwrXxNgqqg/zh-cn_image_0000002815580734.png) 
 
 | hotpink  | #ff69b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/6whJpX3jTh-3NsIGWE57Sg/zh-cn_image_0000002843860475.png) 
 
 | indianred  | #cd5c5c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/QFYK6QTFTza84TrAUU8-tA/zh-cn_image_0000002843780495.png) 
 
 | indigo  | #4b0082  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/3UqGDeERROSjXa45UOfizw/zh-cn_image_0000002815740706.png) 
 
 | ivory  | #fffff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/xCUe6lKbT5W5vg6-JRN-MA/zh-cn_image_0000002815580736.png) 
 
 | khaki  | #f0e68c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/NGipH4qfSHugkTEgxZP69w/zh-cn_image_0000002843860477.png) 
 
 | lavender  | #e6e6fa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/om8TWMMLQYiRT-kGWG7Jgw/zh-cn_image_0000002843780497.png) 
 
 | lavenderblush  | #fff0f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/4Ry6n3a8Qfya_gdFz8iJWQ/zh-cn_image_0000002815740708.png) 
 
 | lawngreen  | #7cfc00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/Z3t4zZY9RwCqZmhl052bmQ/zh-cn_image_0000002815580738.png) 
 
 | lemonchiffon  | #fffacd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/xviXvfnvSzyjoYHjE9vZ9A/zh-cn_image_0000002843860479.png) 
 
 | lightblue  | #add8e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/8eNkuyhrSvWu8Fnm6gafmA/zh-cn_image_0000002843780499.png) 
 
 | lightcoral  | #f08080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/Kj7jcBbWRiyR1MXko_-NAw/zh-cn_image_0000002815740710.png) 
 
 | lightcyan  | #e0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/_YTbNqKqRPGbPfKqJeWNEg/zh-cn_image_0000002815580740.png) 
 
 | lightgoldenrodyellow  | #fafad2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/Uh60v7EbSu2qswMUdygymg/zh-cn_image_0000002843860481.png) 
 
 | lightgray  | #d3d3d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/talMZwNiSNGuOiov8uTWUA/zh-cn_image_0000002843780501.png) 
 
 | lightgreen  | #90ee90  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/PHdSzo3STdiiLpNkta0Uew/zh-cn_image_0000002815740712.png) 
 
 | lightpink  | #ffb6c1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/rM45yGMBQmOlUnCBxn7owg/zh-cn_image_0000002815580742.png) 
 
 | lightsalmon  | #ffa07a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/EKtnVgbHTT6Upg0VUu-gQg/zh-cn_image_0000002843860483.png) 
 
 | lightseagreen  | #20b2aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/ZHDBZiEzTXOGWfuZiuba5Q/zh-cn_image_0000002843780503.png) 
 
 | lightskyblue  | #87cefa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/vBjUgVsRTfyLaiEeT_b8Yg/zh-cn_image_0000002815740714.png) 
 
 | lightslategray  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/99w7Sq3ATYO7ynyZhWMLcA/zh-cn_image_0000002815580744.png) 
 
 | lightslategrey  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/u_hqPEiiRVK4usMOnM1lmA/zh-cn_image_0000002843860485.png) 
 
 | lightsteelblue  | #b0c4de  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/NILvrDk5TrmgMDTbTsahSQ/zh-cn_image_0000002843780505.png) 
 
 | lightyellow  | #ffffe0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/J9iOv4ESR4CU-0odOi7rhA/zh-cn_image_0000002815740716.png) 
 
 | lime  | #00ff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/-EYq1xSFS6CkAH_L5b4o6A/zh-cn_image_0000002815580746.png) 
 
 | limegreen  | #32cd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/lKovKL4FRmSb6Q_-jjy4rg/zh-cn_image_0000002843860487.png) 
 
 | linen  | #faf0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/fs3ZRh_0TbOXSSO1X4qdqg/zh-cn_image_0000002843780507.png) 
 
 | magenta  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/ItefEvswSf-o4m-dLgfbFg/zh-cn_image_0000002815740718.png) 
 
 | maroon  | #800000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/632TjEskTuuOCuXzxIO1-w/zh-cn_image_0000002815580748.png) 
 
 | mediumaquamarine  | #66cdaa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/6AYRj0YlQ6uif62QcL19Uw/zh-cn_image_0000002843860489.png) 
 
 | mediumblue  | #0000cd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/iTtHm_HnRb29OEk40ufOaA/zh-cn_image_0000002843780509.png) 
 
 | mediumorchid  | #ba55d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/2HKH_QDASGWAYLDKZ4RmVw/zh-cn_image_0000002815740720.png) 
 
 | mediumpurple  | #9370db  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/2cZfSWI8SHyW68JTY7tpSA/zh-cn_image_0000002815580750.png) 
 
 | mediumseagreen  | #3cb371  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/vih22CCwSoOS2pyQSMCppA/zh-cn_image_0000002843860491.png) 
 
 | mediumslateblue  | #7b68ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/Ba1h1eqFSD-0KydLH0Dvwg/zh-cn_image_0000002843780511.png) 
 
 | mediumspringgreen  | #00fa9a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/nJ7-y9TZQXSIc5WIxfCMmQ/zh-cn_image_0000002815740722.png) 
 
 | mediumturquoise  | #48d1cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/BmE-r-MlSD-UfmZr8zURzQ/zh-cn_image_0000002815580752.png) 
 
 | mediumvioletred  | #c71585  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/2fJNFbT0QpGTh9q-M0PGPw/zh-cn_image_0000002843860493.png) 
 
 | midnightblue  | #191970  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/3r4Im5zgRguzsT-M9rxcCg/zh-cn_image_0000002843780513.png) 
 
 | mintcream  | #f5fffa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/CXz4J7J8RRa9cbDrEmtjEA/zh-cn_image_0000002815740724.png) 
 
 | mistyrose  | #ffe4e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/l0rHIyfEQVi-fEEU-DugiQ/zh-cn_image_0000002815580754.png) 
 
 | moccasin  | #ffe4b5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/g3IKABvrTcetqO1YLhlGOw/zh-cn_image_0000002843860495.png) 
 
 | navajowhite  | #ffdead  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/z2VWOaRnRnONYViIU50Vew/zh-cn_image_0000002843780515.png) 
 
 | navy  | #000080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/bZCQBYyfTEaJyhidc4bhoQ/zh-cn_image_0000002815740726.png) 
 
 | oldlace  | #fdf5e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/pjY9pYTOQB6WI9Q0gFkdIw/zh-cn_image_0000002815580756.png) 
 
 | olive  | #808000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/aC6DxWHDQsaHKQ6X6y1jWg/zh-cn_image_0000002843860497.png) 
 
 | olivedrab  | #6b8e23  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/MB02bo8NRQijG9q__0m2rQ/zh-cn_image_0000002843780517.png) 
 
 | orange  | #ffa500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/28Toyb53T0qPeIIhlkKIjA/zh-cn_image_0000002815740728.png) 
 
 | orangered  | #ff4500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/SKtGaQ4BTumpu99RanNxgg/zh-cn_image_0000002815580758.png) 
 
 | orchid  | #da70d6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/bGm5ITtkTp2PwjEeL13ALw/zh-cn_image_0000002843860499.png) 
 
 | palegoldenrod  | #eee8aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/M3tbQTvJR_WKWYxRnz0Lwg/zh-cn_image_0000002843780519.png) 
 
 | palegreen  | #98fb98  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/ogHdII25RkGT5T4kpPXMvw/zh-cn_image_0000002815740730.png) 
 
 | paleturquoise  | #afeeee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/d_r-LcJHSJamYfj95HcmVw/zh-cn_image_0000002815580760.png) 
 
 | palevioletred  | #db7093  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/QB_byBz_SqS-Cj8LRSmfIw/zh-cn_image_0000002843860501.png) 
 
 | papayawhip  | #ffefd5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/ARZ-VZ7jTmqW9zR_rFxGNw/zh-cn_image_0000002843780521.png) 
 
 | peachpuff  | #ffdab9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/Lbb5nZeOS5GTs7LoZiQbsA/zh-cn_image_0000002815740732.png) 
 
 | peru  | #cd853f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/6iZ9RS5bThmxsTJ2KcJuBw/zh-cn_image_0000002815580762.png) 
 
 | pink  | #ffc0cb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/MX3lslLKSz-TjXj6MMjeZw/zh-cn_image_0000002843860503.png) 
 
 | plum  | #dda0dd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/7U0OT4ZJRNePky8rQK-k6g/zh-cn_image_0000002843780523.png) 
 
 | powderblue  | #b0e0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/Whw_rqluTPuHk_HdpUoHIg/zh-cn_image_0000002815740734.png) 
 
 | purple  | #800080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/UGYRFVxuRwmvbtlIiTI0fA/zh-cn_image_0000002815580764.png) 
 
 | rebeccapurple  | #663399  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/qag-d1MZTeaMUyj7MvDgyg/zh-cn_image_0000002843860505.png) 
 
 | red  | #ff0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/K4_RBn3-SfyYCIcVg4YN-Q/zh-cn_image_0000002843780525.png) 
 
 | rosybrown  | #bc8f8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/oiAuqFPcSFu1LOlLH7hEdw/zh-cn_image_0000002815740736.png) 
 
 | royalblue  | #4169e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/VM2wtfR5S-y-FPGCNGSAQA/zh-cn_image_0000002815580766.png) 
 
 | saddlebrown  | #8b4513  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/99mfXHeORtaO-CyfztEKkA/zh-cn_image_0000002843860507.png) 
 
 | salmon  | #fa8072  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/Rswma_JATmq4PHx8U5lxKQ/zh-cn_image_0000002843780527.png) 
 
 | sandybrown  | #f4a460  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/6rCK_hP4RamkxCQzPkpxCQ/zh-cn_image_0000002815740738.png) 
 
 | seagreen  | #2e8b57  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/tDStNI9pQe-77YrKRWKgOA/zh-cn_image_0000002815580768.png) 
 
 | seashell  | #fff5ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/TfbEuaMaQHWVoELuhlc_5A/zh-cn_image_0000002843860509.png) 
 
 | sienna  | #a0522d  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/2LMMF79kQWG2-yeBQydyow/zh-cn_image_0000002843780529.png) 
 
 | silver  | #c0c0c0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/bGD1a_AhQPuMVlhAgjE21w/zh-cn_image_0000002815740740.png) 
 
 | skyblue  | #87ceeb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/SZ45xRytQS-AD4Be3J7U4g/zh-cn_image_0000002815580770.png) 
 
 | slateblue  | #6a5acd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/aIX78bUtR9-q0OAAXh1nYg/zh-cn_image_0000002843860511.png) 
 
 | slategray  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/3EMrFfXhTNW6gdGJwuUWiQ/zh-cn_image_0000002843780531.png) 
 
 | slategrey  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/WBxlEjL5Ra20hxS92HJ2_Q/zh-cn_image_0000002843780531.png) 
 
 | snow  | #fffafa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/WDKF7XzYTruYJv_dDwPqKA/zh-cn_image_0000002815740742.png) 
 
 | springgreen  | #00ff7f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/6W_sXgJgQQqTOe7f_NbrsA/zh-cn_image_0000002815580772.png) 
 
 | steelblue  | #4682b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/iKEOVaeORZifljOd366wUg/zh-cn_image_0000002843860513.png) 
 
 | tan  | #d2b48c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/cVbrTRzfQo2AJkmwYVu1rA/zh-cn_image_0000002843780533.png) 
 
 | teal  | #008080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/BVZ-vfizQbGijdDvH0AM7Q/zh-cn_image_0000002815740744.png) 
 
 | thistle  | #d8bfd8  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/fKnfqkgVRjKUcjIZ-A2TPA/zh-cn_image_0000002815580774.png) 
 
 | tomato  | #ff6347  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/tG9vrGV2S8iy_sp8-Hecug/zh-cn_image_0000002843860515.png) 
 
 | turquoise  | #40e0d0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/jGJNaXiUShSG9K_skHD--g/zh-cn_image_0000002843780535.png) 
 
 | violet  | #ee82ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/uy4W0_DPQEm97Yc_ee2XUQ/zh-cn_image_0000002815740746.png) 
 
 | wheat  | #f5deb3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/Q7dZaIiFRYSwaONqNdx7Tg/zh-cn_image_0000002815580776.png) 
 
 | white  | #ffffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/PpuUPiy_R5qz6DIshc84Yw/zh-cn_image_0000002843860517.png) 
 
 | whitesmoke  | #f5f5f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/HwjdvqYXTw6PIn4wvk90ew/zh-cn_image_0000002843780537.png) 
 
 | yellow  | #ffff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/YCSpiGhfSsyvO4eh0ja4UQ/zh-cn_image_0000002815740748.png) 
 
 | yellowgreen  | #9acd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/LKtQtMs4TFGzC8yqj0qEQQ/zh-cn_image_0000002815580778.png)
