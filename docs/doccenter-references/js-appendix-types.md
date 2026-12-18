[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-appendix-types)

[]()[]()  
# 数据类型说明
 
 
[]()[]()
#### 长度类型
 


 | 名称  | 类型定义  | 描述 
  
 | length  | string | number  | 
用于描述尺寸单位，输入为number类型时，使用px单位；输入为string类型时，需要显式指定像素单位，当前支持的像素单位有：
 
- px：逻辑尺寸单位。
 
- fp6+：字体尺寸单位，会随系统字体大小设置发生变化，仅支持文本类组件设置相应的字体大小。
  
 
 | percentage  | string  | 百分比尺寸单位，如“50%”。 
  
 
 
  
[]()[]()
#### 颜色类型
 


 | 名称  | 类型定义  | 描述 
  
 | color  | string | 颜色枚举字符串  | 
用于描述颜色信息，JS脚本中不支持颜色枚举格式。
 
字符串格式如下：
 
- 'rgb(255, 255, 255)'
 
- 'rgba(255, 255, 255, 1.0)'
 
- HEX格式：'#rrggbb'、'#aarrggbb'。
 
- 枚举格式：'black'、'white'。
  
  
 
 
表1 当前支持的颜色枚举
  


 | 枚举名称  | 对应颜色  | 颜色 
  
 | aliceblue  | #f0f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/DMAU67TiQfy7u1tNQC4w7Q/zh-cn_image_0000002838486327.png) 
 
 | antiquewhite  | #faebd7  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/uz_8l6PxRa-f9B828Ofq3Q/zh-cn_image_0000002810366400.png) 
 
 | aqua  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/PEjge0A0Smiv7WVRAhKyEw/zh-cn_image_0000002838526299.png) 
 
 | aquamarine  | #7fffd4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/Kbvhnk0ZTn64DoTi2DDiCg/zh-cn_image_0000002810526396.png) 
 
 | azure  | #f0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/92a7hejMSIi1oOMIoeZ8lQ/zh-cn_image_0000002838486329.png) 
 
 | beige  | #f5f5dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/Kuzg9dFgRU-oQ76qH4oDgA/zh-cn_image_0000002810366402.png) 
 
 | bisque  | #ffe4c4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/D2Mfk_IxRI2_e1M4K8sTuA/zh-cn_image_0000002838526301.png) 
 
 | black  | #000000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/od5h22OlS8GXfwSs-fZjFg/zh-cn_image_0000002810526398.png) 
 
 | blanchedalmond  | #ffebcd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/MIFV1HyqQV61RbtGjerr6g/zh-cn_image_0000002838486331.png) 
 
 | blue  | #0000ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/9UWnwaIbSBCPAUM33Li9hQ/zh-cn_image_0000002810366404.png) 
 
 | blueviolet  | #8a2be2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/8NxKlEgRRxmKnQPOAv0z9g/zh-cn_image_0000002838526303.png) 
 
 | brown  | #a52a2a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/R9bDtBEFRBmyMcNIrfeOdg/zh-cn_image_0000002810526400.png) 
 
 | burlywood  | #deb887  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/bt0N8FDBS-Kmsa0xbjZ5CQ/zh-cn_image_0000002838486333.png) 
 
 | cadetblue  | #5f9ea0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/f1nK6TIZSD-dL-4VTb6pkA/zh-cn_image_0000002810366406.png) 
 
 | chartreuse  | #7fff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/S3BIvuodS1SNYh5ifoeFZw/zh-cn_image_0000002838526305.png) 
 
 | chocolate  | #d2691e  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/BA7z9b4zRmOzP1w83wuYvg/zh-cn_image_0000002810526402.png) 
 
 | coral  | #ff7f50  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/9B8mNzoTSWGUmm3FXohFyg/zh-cn_image_0000002838486335.png) 
 
 | cornflowerblue  | #6495ed  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/NUkunYL0Tiu_m1LdeY2V5A/zh-cn_image_0000002810366408.png) 
 
 | cornsilk  | #fff8dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/PoMsRM3CQKmZXCjwkwiqqw/zh-cn_image_0000002838526307.png) 
 
 | crimson  | #dc143c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/p5_K2WhIQkiNK8d1ClVDpA/zh-cn_image_0000002810526404.png) 
 
 | cyan  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/cRXyoUKvT26RAW5FLgRgew/zh-cn_image_0000002838486337.png) 
 
 | darkblue  | #00008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/rfxiSs4JSnOLRW8Y7iv4XA/zh-cn_image_0000002810366410.png) 
 
 | darkcyan  | #008b8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/xVyhdRrzSeKzmK0j11YAMQ/zh-cn_image_0000002838526309.png) 
 
 | darkgoldenrod  | #b8860b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/eKx5rZEeSS2RFtYslZGrjQ/zh-cn_image_0000002810526406.png) 
 
 | darkgray  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/yK_XuzGFRJmomzuRvAj2Tg/zh-cn_image_0000002838486339.png) 
 
 | darkgreen  | #006400  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/ixxcA3XATzqXHtdEB_TYfg/zh-cn_image_0000002810366412.png) 
 
 | darkgrey  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/i6dvOXEzStKiSRuBgxOrsg/zh-cn_image_0000002838526311.png) 
 
 | darkkhaki  | #bdb76b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/dcI-FEBOQZuojG285CrSig/zh-cn_image_0000002810526408.png) 
 
 | darkmagenta  | #8b008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/bodpUQ4yTW-25BEwqpaDmA/zh-cn_image_0000002838486341.png) 
 
 | darkolivegreen  | #556b2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/RMW9rm4HRiqDa_DREibuCQ/zh-cn_image_0000002810366414.png) 
 
 | darkorange  | #ff8c00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/sDMKD7w3SmS_t6up3Ewj-g/zh-cn_image_0000002838526313.png) 
 
 | darkorchid  | #9932cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/KoIPOjEnQOu4X2k5xrNZxA/zh-cn_image_0000002810526410.png) 
 
 | darkred  | #8b0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/y6lxKnMqS_y0uK5ixuWXeA/zh-cn_image_0000002838486343.png) 
 
 | darksalmon  | #e9967a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/ajAK-fmESz2AK-p9NTU6mQ/zh-cn_image_0000002810366416.png) 
 
 | darkseagreen  | #8fbc8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/mUmu66hCRAabc7VMRi7qQw/zh-cn_image_0000002838526315.png) 
 
 | darkslateblue  | #483d8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/mHNzxO0IShulaPXB0XXh9A/zh-cn_image_0000002810526412.png) 
 
 | darkslategray  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/9KMOfz5zSFCQC8ImKv4iWQ/zh-cn_image_0000002838486345.png) 
 
 | darkslategrey  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/XvN4pA5DSZWoU3QfyrsHZQ/zh-cn_image_0000002810366418.png) 
 
 | darkturquoise  | #00ced1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/4H-PE6JeTQKY8k4al3zvrg/zh-cn_image_0000002838526317.png) 
 
 | darkviolet  | #9400d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/CwYHrEqFT76nHYuTktQk8w/zh-cn_image_0000002810526414.png) 
 
 | deeppink  | #ff1493  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/Pa47DwJBQ7OULtN9n0fIBg/zh-cn_image_0000002838486347.png) 
 
 | deepskyblue  | #00bfff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/eNOP5DfCQ8aCswU7vMV56A/zh-cn_image_0000002810366420.png) 
 
 | dimgray  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/PJd7lJ6ESXaVqmYIsFRjQw/zh-cn_image_0000002838526319.png) 
 
 | dimgrey  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/3FxjfhUZQFmckri8attwAg/zh-cn_image_0000002810526416.png) 
 
 | dodgerblue  | #1e90ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/NckyRLd-TW2kJzMOnV6sHg/zh-cn_image_0000002838486349.png) 
 
 | firebrick  | #b22222  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/Qh4nduwBQTiRXQDVKM8q3g/zh-cn_image_0000002810366422.png) 
 
 | floralwhite  | #fffaf0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/txqpXH_nTTy99KN5uj4xqg/zh-cn_image_0000002838526321.png) 
 
 | forestgreen  | #228b22  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/YzltSib5SLaVXk5-LRIHqg/zh-cn_image_0000002810526418.png) 
 
 | fuchsia  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/RSSG6HlyQeyXe1_a5bN_Cw/zh-cn_image_0000002838486351.png) 
 
 | gainsboro  | #dcdcdc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/eOBKYhpVRcuFkP8eARbQHA/zh-cn_image_0000002810366424.png) 
 
 | ghostwhite  | #f8f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/tuE_BGhiQlK6N_5iJOdJ4g/zh-cn_image_0000002838526323.png) 
 
 | gold  | #ffd700  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/KRzHtsUZQliIZm-uU9SDgA/zh-cn_image_0000002810526420.png) 
 
 | goldenrod  | #daa520  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/lPsWhK4LTjKbXjg5P_6f6Q/zh-cn_image_0000002838486353.png) 
 
 | gray  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/cXKW-3ZeS_6YT4kXmhss0g/zh-cn_image_0000002810366426.png) 
 
 | green  | #008000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/bv0WDFYrT1OMV0pamZV7wg/zh-cn_image_0000002838526325.png) 
 
 | greenyellow  | #adff2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/JtR2NFmYTXaYnby7H_Y4YQ/zh-cn_image_0000002810526422.png) 
 
 | grey  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/Umd-kts7SxyrYp0Fm30GxA/zh-cn_image_0000002838486355.png) 
 
 | honeydew  | #f0fff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/8K0sEXtmReWvWUu-sqg7tA/zh-cn_image_0000002810366428.png) 
 
 | hotpink  | #ff69b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/x7nRGrQjTayuVZizYdAu4Q/zh-cn_image_0000002838526327.png) 
 
 | indianred  | #cd5c5c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/Y9XFVxN4TVeCz8PtOD8xjg/zh-cn_image_0000002810526424.png) 
 
 | indigo  | #4b0082  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/wNKXkUzuTC2L3A3-pSA2CA/zh-cn_image_0000002838486357.png) 
 
 | ivory  | #fffff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/umgiuKiASXC_I6hgKQjNdg/zh-cn_image_0000002810366430.png) 
 
 | khaki  | #f0e68c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/O-FXPed-RLOGpTbVKma2-A/zh-cn_image_0000002838526329.png) 
 
 | lavender  | #e6e6fa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/ZF-dCdGERh2-TbZH6XV4wA/zh-cn_image_0000002810526426.png) 
 
 | lavenderblush  | #fff0f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/RY-_9VbFRkO-OpTOk7c9yQ/zh-cn_image_0000002838486359.png) 
 
 | lawngreen  | #7cfc00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/IUvVUlOFRGmZYHC_rmGNyg/zh-cn_image_0000002810366432.png) 
 
 | lemonchiffon  | #fffacd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/qoLHeNA8TQGw4ENMpc8ZOg/zh-cn_image_0000002838526331.png) 
 
 | lightblue  | #add8e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/5saJ2cEITXSIiB5C1v-srQ/zh-cn_image_0000002810526428.png) 
 
 | lightcoral  | #f08080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/mCW_F4pVTVOLRj7QNRFeSg/zh-cn_image_0000002838486361.png) 
 
 | lightcyan  | #e0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/yzerI-ghTRerFyqkCYoVHg/zh-cn_image_0000002810366434.png) 
 
 | lightgoldenrodyellow  | #fafad2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/UOhChtydSPOsQ1MwHhb_Og/zh-cn_image_0000002838526333.png) 
 
 | lightgray  | #d3d3d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/r2htHdRlS4ePNEq6Xers9g/zh-cn_image_0000002810526430.png) 
 
 | lightgreen  | #90ee90  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/KOMk8-HKToW9ws_fPoyimg/zh-cn_image_0000002838486363.png) 
 
 | lightpink  | #ffb6c1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/053pPIpnSkONGivwNCRrRQ/zh-cn_image_0000002810366436.png) 
 
 | lightsalmon  | #ffa07a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/Jf55LMbmSpqCK1ReNB0ScQ/zh-cn_image_0000002838526335.png) 
 
 | lightseagreen  | #20b2aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/QwsdyNGBSwOHfS_Zvf_p5Q/zh-cn_image_0000002810526432.png) 
 
 | lightskyblue  | #87cefa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/U1CxPskcR42p3Jf8yjZKZQ/zh-cn_image_0000002838486365.png) 
 
 | lightslategray  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/0RyKoP3PRiGTY755vmjM7g/zh-cn_image_0000002810366438.png) 
 
 | lightslategrey  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/RsHfmqf3SW6aCWJjXSo-gw/zh-cn_image_0000002838526337.png) 
 
 | lightsteelblue  | #b0c4de  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/wZ12Fk5nS1-clPX3PTNHCA/zh-cn_image_0000002810526434.png) 
 
 | lightyellow  | #ffffe0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/V74ijDHPTqWNOz3qfZxTCg/zh-cn_image_0000002838486367.png) 
 
 | lime  | #00ff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/D9EDD2RXTHKXFWn7ogU6Jg/zh-cn_image_0000002810366440.png) 
 
 | limegreen  | #32cd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/eVpIYU8pT_Ckvu_xoceK2g/zh-cn_image_0000002838526339.png) 
 
 | linen  | #faf0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/hUwKy8LrRACEjzc0uCwsVQ/zh-cn_image_0000002810526436.png) 
 
 | magenta  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/44RQzlmUQx6pz4Wuov8R0g/zh-cn_image_0000002838486369.png) 
 
 | maroon  | #800000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/bINYp-VeQc-JOt6uEwTC3Q/zh-cn_image_0000002810366442.png) 
 
 | mediumaquamarine  | #66cdaa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/F9SV0kqBSPaa7zOH8AIn3A/zh-cn_image_0000002838526341.png) 
 
 | mediumblue  | #0000cd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/VhiHhzsXS6qC8Jo-7s8ouA/zh-cn_image_0000002810526438.png) 
 
 | mediumorchid  | #ba55d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/l2xJyVIKQRydZ6RHhULbdw/zh-cn_image_0000002838486371.png) 
 
 | mediumpurple  | #9370db  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/VP_T0TzAToCAeAlN0VuJ4Q/zh-cn_image_0000002810366444.png) 
 
 | mediumseagreen  | #3cb371  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/TRfoReKER-Wsvvedh3fqJw/zh-cn_image_0000002838526343.png) 
 
 | mediumslateblue  | #7b68ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/uoUG6j2pTieOMwh4Ebz5gQ/zh-cn_image_0000002810526440.png) 
 
 | mediumspringgreen  | #00fa9a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/A7dWZQAPTcm6BvRUrpxZEg/zh-cn_image_0000002838486373.png) 
 
 | mediumturquoise  | #48d1cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/YWJZlHgYTxmwWl_khyrSIg/zh-cn_image_0000002810366446.png) 
 
 | mediumvioletred  | #c71585  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/P4-U5GnXQhCGtG87Oz1g0Q/zh-cn_image_0000002838526345.png) 
 
 | midnightblue  | #191970  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/bB8DsYAHRVG4NGZcNHRfYA/zh-cn_image_0000002810526442.png) 
 
 | mintcream  | #f5fffa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/W811ZZtHTHCvK-cTQVDLhw/zh-cn_image_0000002838486375.png) 
 
 | mistyrose  | #ffe4e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/GWKKXJN5SsGhlmfdv8FO1g/zh-cn_image_0000002810366448.png) 
 
 | moccasin  | #ffe4b5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/EuvBiURvSASDTBQ924LESA/zh-cn_image_0000002838526347.png) 
 
 | navajowhite  | #ffdead  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/70OdoxAMQkyZc0a-Z2R0dA/zh-cn_image_0000002810526444.png) 
 
 | navy  | #000080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/tlSO_0LsTSu-hqlQ4uKvQQ/zh-cn_image_0000002838486377.png) 
 
 | oldlace  | #fdf5e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/QQYC-8phTLWnIu9zMm6HSQ/zh-cn_image_0000002810366450.png) 
 
 | olive  | #808000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/6cft3yINSAukBwgVzNzRWQ/zh-cn_image_0000002838526349.png) 
 
 | olivedrab  | #6b8e23  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/ZX8V5uKGT9y6ugRLvePSyA/zh-cn_image_0000002810526446.png) 
 
 | orange  | #ffa500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/_quHcEKySTCXWW-qyYQnkQ/zh-cn_image_0000002838486379.png) 
 
 | orangered  | #ff4500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/TBsCNapnQ4q9W_nwrVRURg/zh-cn_image_0000002810366452.png) 
 
 | orchid  | #da70d6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/ilrTgZ1RSHqhC2-_DUEkUw/zh-cn_image_0000002838526351.png) 
 
 | palegoldenrod  | #eee8aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/vW9LpLXRSP-_5EspM3eoLQ/zh-cn_image_0000002810526448.png) 
 
 | palegreen  | #98fb98  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/ugQAsxLrTnWJPqNFMC2JqQ/zh-cn_image_0000002838486381.png) 
 
 | paleturquoise  | #afeeee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/dlI1t79kTROLrVfqaus5cg/zh-cn_image_0000002810366454.png) 
 
 | palevioletred  | #db7093  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/xBrEq62cSZm9wauhw4Zq_A/zh-cn_image_0000002838526353.png) 
 
 | papayawhip  | #ffefd5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/oZ9639K1Qs-8D_evqI5S1g/zh-cn_image_0000002810526450.png) 
 
 | peachpuff  | #ffdab9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/QDyYB7HdRmyHaqfulkMQIg/zh-cn_image_0000002838486383.png) 
 
 | peru  | #cd853f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/v9db0dzFSUmfDrLnfcMQ9Q/zh-cn_image_0000002810366456.png) 
 
 | pink  | #ffc0cb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/7YsJvPLBQO2lzsG-rBUxJw/zh-cn_image_0000002838526355.png) 
 
 | plum  | #dda0dd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/mjH_uQwSS9ytM4Hk4N03zg/zh-cn_image_0000002810526452.png) 
 
 | powderblue  | #b0e0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/ws5zrX90QdyrpYxoaJz0Bg/zh-cn_image_0000002838486385.png) 
 
 | purple  | #800080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/G4CEbdDRQruYFehrZHcznQ/zh-cn_image_0000002810366458.png) 
 
 | rebeccapurple  | #663399  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/bjfGskNFSlyiLOwClyCSOA/zh-cn_image_0000002838526357.png) 
 
 | red  | #ff0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/NbSo71MLQOi7QYFCx0_qNQ/zh-cn_image_0000002810526454.png) 
 
 | rosybrown  | #bc8f8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/ThMVoGzOT_SKusd45ZcuJQ/zh-cn_image_0000002838486387.png) 
 
 | royalblue  | #4169e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/nHbjkGwkTX2tgf0U16pgbA/zh-cn_image_0000002810366460.png) 
 
 | saddlebrown  | #8b4513  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/4DGg73j9QMGhYCWPBNLSTQ/zh-cn_image_0000002838526359.png) 
 
 | salmon  | #fa8072  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/t4Nje29QQoGwYMk3FdOGfw/zh-cn_image_0000002810526456.png) 
 
 | sandybrown  | #f4a460  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/kJvsODN9TxCV6dok2dukDg/zh-cn_image_0000002838486389.png) 
 
 | seagreen  | #2e8b57  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/seNDMbQ2Qo68wNx-Yo0t0Q/zh-cn_image_0000002810366462.png) 
 
 | seashell  | #fff5ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/JsFHxuyFQdilayxgIHmULA/zh-cn_image_0000002838526361.png) 
 
 | sienna  | #a0522d  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/qgc6LDRVTMimPpfxPUxZqg/zh-cn_image_0000002810526458.png) 
 
 | silver  | #c0c0c0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/d1WCMmwaRWOrOmn4Wf9xcw/zh-cn_image_0000002838486391.png) 
 
 | skyblue  | #87ceeb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/Kp11w52eQ1qKRFjvoXC8Hw/zh-cn_image_0000002810366464.png) 
 
 | slateblue  | #6a5acd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/6OUXzjcuSnGJGKm5uxauIw/zh-cn_image_0000002838526363.png) 
 
 | slategray  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/Q7iH1hfIQla3HXbW9jJkYQ/zh-cn_image_0000002810526460.png) 
 
 | slategrey  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/e5oO4bmiSDao853nHJAt4w/zh-cn_image_0000002838486393.png) 
 
 | snow  | #fffafa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/FWga5GeGSJa5jeTQKhLN9Q/zh-cn_image_0000002810366466.png) 
 
 | springgreen  | #00ff7f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/lyb1R-vsShK8BWkNw6ecag/zh-cn_image_0000002838526365.png) 
 
 | steelblue  | #4682b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/va5yjnxbR9-PAsf7Sza0DA/zh-cn_image_0000002810526462.png) 
 
 | tan  | #d2b48c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/mPDFO4X6Rd6vBTs9KI-a0w/zh-cn_image_0000002838486395.png) 
 
 | teal  | #008080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/R-D5nS43RwyrG7K2Ib7fMA/zh-cn_image_0000002810366468.png) 
 
 | thistle  | #d8bfd8  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/hsZ519DCRfqpTiDeL1GqRg/zh-cn_image_0000002838526367.png) 
 
 | tomato  | #ff6347  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/ZsRUnc_5RSm-sjttZxgFhA/zh-cn_image_0000002810526464.png) 
 
 | turquoise  | #40e0d0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/XPwFoSA4SIOMJS5rVdIUCg/zh-cn_image_0000002838486397.png) 
 
 | violet  | #ee82ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/TDWsGq77SIuH0VPMrRebJA/zh-cn_image_0000002810366470.png) 
 
 | wheat  | #f5deb3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/mTTohJbISlGKISC0jY2T4g/zh-cn_image_0000002838526369.png) 
 
 | white  | #ffffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/1E5NzgZJS4yb_VneS2NObA/zh-cn_image_0000002810526466.png) 
 
 | whitesmoke  | #f5f5f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/q-au0KcKQbaYdkE1sJ70OA/zh-cn_image_0000002838486399.png) 
 
 | yellow  | #ffff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/-w82e7KRQ5u-NSQ2ujs_Sg/zh-cn_image_0000002810366472.png) 
 
 | yellowgreen  | #9acd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/iSp9Vy8pRDKmtgZlJjfrLA/zh-cn_image_0000002838526371.png)
