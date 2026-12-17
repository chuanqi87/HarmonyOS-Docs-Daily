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
  
 | aliceblue  | #f0f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/GRvwJOy4QbW2HQYwwpcPkQ/zh-cn_image_0000002806147874.png) 
 
 | antiquewhite  | #faebd7  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/6g7PeAcXRLiG6MtaGXzAug/zh-cn_image_0000002834387627.png) 
 
 | aqua  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/eR7JJHtfROmxs-VxRiW2Jw/zh-cn_image_0000002805987938.png) 
 
 | aquamarine  | #7fffd4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/Jpu7i_e1QtaCFH8UKObBCg/zh-cn_image_0000002834467627.png) 
 
 | azure  | #f0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/Y2t8Ym_LSNGenPvCjO0IOQ/zh-cn_image_0000002806147876.png) 
 
 | beige  | #f5f5dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/dij8-jvOQUqALp2G8hVbTg/zh-cn_image_0000002834387631.png) 
 
 | bisque  | #ffe4c4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/c7XdPEF6TJqpvUbriogNVA/zh-cn_image_0000002805987940.png) 
 
 | black  | #000000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/G8sAdUS9RcOZOLLIB06jmg/zh-cn_image_0000002834467629.png) 
 
 | blanchedalmond  | #ffebcd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/XGKlfU4LTeOsmff6CPgnvA/zh-cn_image_0000002806147878.png) 
 
 | blue  | #0000ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/I989hZrkQjCBSdiHGyW6Lg/zh-cn_image_0000002834387633.png) 
 
 | blueviolet  | #8a2be2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/Na82lyOLS4CxFQywWqDItQ/zh-cn_image_0000002805987942.png) 
 
 | brown  | #a52a2a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/moiIrZ0eRBa__ECuvv39Jw/zh-cn_image_0000002834467631.png) 
 
 | burlywood  | #deb887  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/XlmQyRX_S5KZhRzlNPoC-A/zh-cn_image_0000002806147880.png) 
 
 | cadetblue  | #5f9ea0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/HQWdpMp7Tjm0AbFX8R-I-A/zh-cn_image_0000002834387635.png) 
 
 | chartreuse  | #7fff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/Bm45q7YHTGeCiaGVgSbRkw/zh-cn_image_0000002805987944.png) 
 
 | chocolate  | #d2691e  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/bca_zBQFQ_6Os5UL5S3oWw/zh-cn_image_0000002834467633.png) 
 
 | coral  | #ff7f50  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/UMQIyMxlTTeuHgwNRm-_Ng/zh-cn_image_0000002806147882.png) 
 
 | cornflowerblue  | #6495ed  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/UKOYM8cPTxeZPZld53KC8w/zh-cn_image_0000002834387637.png) 
 
 | cornsilk  | #fff8dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/P7oRkw9iTS-6eu0BX8hj3A/zh-cn_image_0000002805987946.png) 
 
 | crimson  | #dc143c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/Zqok1NKUR4-wk-EZRN62eQ/zh-cn_image_0000002834467635.png) 
 
 | cyan  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/2o9eCcDaRCKZlROizYv-YQ/zh-cn_image_0000002806147884.png) 
 
 | darkblue  | #00008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/3N25Iex2RhyRx9_0MBsfRA/zh-cn_image_0000002834387639.png) 
 
 | darkcyan  | #008b8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/IIs4Y8x1So-MobiDJGmoUA/zh-cn_image_0000002805987948.png) 
 
 | darkgoldenrod  | #b8860b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/4ZuPhnHBRLe_wRyQbfd5IA/zh-cn_image_0000002834467637.png) 
 
 | darkgray  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/51K5vwVmRFKDIvCRxEc_lw/zh-cn_image_0000002806147886.png) 
 
 | darkgreen  | #006400  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/Dd--kA5SSaCJ6Yl5mOS-aw/zh-cn_image_0000002834387641.png) 
 
 | darkgrey  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/cMa9Ph3aT0maFlPnsCwueA/zh-cn_image_0000002805987950.png) 
 
 | darkkhaki  | #bdb76b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/RUwgBAQsSKC3hYYO4ahEvA/zh-cn_image_0000002834467639.png) 
 
 | darkmagenta  | #8b008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/7Oma47l-RtmMSiAjf_DZVA/zh-cn_image_0000002806147888.png) 
 
 | darkolivegreen  | #556b2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/OrHYEko6TJ-1WE_NOhR5jA/zh-cn_image_0000002834387643.png) 
 
 | darkorange  | #ff8c00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/HuOBb07lRiGuyTNsBzAyhA/zh-cn_image_0000002805987952.png) 
 
 | darkorchid  | #9932cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/AWORwsuxT56TSYc2PHtUUA/zh-cn_image_0000002834467641.png) 
 
 | darkred  | #8b0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/gD6bchURSiOHeRNE-ZKgDA/zh-cn_image_0000002806147890.png) 
 
 | darksalmon  | #e9967a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/x0spXKibSF-kvOsqs7Cktw/zh-cn_image_0000002834387645.png) 
 
 | darkseagreen  | #8fbc8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/ubxs_UYFQI2t-1PbvELr0w/zh-cn_image_0000002805987954.png) 
 
 | darkslateblue  | #483d8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/y4wg7yIhTCqg_TwvV0QsaA/zh-cn_image_0000002834467643.png) 
 
 | darkslategray  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/eNI35Bv_RyG99tSzziBDMw/zh-cn_image_0000002806147892.png) 
 
 | darkslategrey  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/hc85MLDgR2ejR-Gyl2LDEg/zh-cn_image_0000002834387647.png) 
 
 | darkturquoise  | #00ced1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/PL-si0EnTq2iH8QLhG0ciA/zh-cn_image_0000002805987956.png) 
 
 | darkviolet  | #9400d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/EMjBxq_fSHOvjsChlPFwOA/zh-cn_image_0000002834467645.png) 
 
 | deeppink  | #ff1493  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/30meB0TqTom20gkGmfmn5A/zh-cn_image_0000002806147894.png) 
 
 | deepskyblue  | #00bfff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/qTB3blxqTBacYwuUr2-90Q/zh-cn_image_0000002834387649.png) 
 
 | dimgray  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/2yTiKbhpTJig8MxrfZs11Q/zh-cn_image_0000002805987958.png) 
 
 | dimgrey  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/SMjw05KqQq2rJBEmR2YEVw/zh-cn_image_0000002834467647.png) 
 
 | dodgerblue  | #1e90ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/EEg8nUVJRbG2ZwWhG7sJPQ/zh-cn_image_0000002806147896.png) 
 
 | firebrick  | #b22222  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/rcCCtYDfQ8Kv9dDuNcimKw/zh-cn_image_0000002834387651.png) 
 
 | floralwhite  | #fffaf0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/6E3mCd7uQQS3U4M9tfc5Ow/zh-cn_image_0000002805987960.png) 
 
 | forestgreen  | #228b22  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/AWY6eqLLRQOhISB245-sOg/zh-cn_image_0000002834467649.png) 
 
 | fuchsia  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/mgaRhIYPShecrJRPjKaLiQ/zh-cn_image_0000002806147898.png) 
 
 | gainsboro  | #dcdcdc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/8Xt7IgJVRleJG0rftTaXmQ/zh-cn_image_0000002834387653.png) 
 
 | ghostwhite  | #f8f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/qKtvJh3dSDy9tvJA4YRukg/zh-cn_image_0000002805987962.png) 
 
 | gold  | #ffd700  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/ur-CdhRzQeWrW7dgKBwmOA/zh-cn_image_0000002834467653.png) 
 
 | goldenrod  | #daa520  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/kunx_X8LTBWLaBTL-yGfRA/zh-cn_image_0000002806147900.png) 
 
 | gray  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/BiD-iXxjQ1uZv7idNCJ7ug/zh-cn_image_0000002834387655.png) 
 
 | green  | #008000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/cTLi6omETNGNl0pn1CBwCw/zh-cn_image_0000002805987964.png) 
 
 | greenyellow  | #adff2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/TAuqgojZRFyuatrTx-pkmw/zh-cn_image_0000002834467655.png) 
 
 | grey  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/YQqkk1LjSUa-KPrajO7-OQ/zh-cn_image_0000002806147902.png) 
 
 | honeydew  | #f0fff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/uOxfp8euRmWawwx8N4mxYw/zh-cn_image_0000002834387657.png) 
 
 | hotpink  | #ff69b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/45gTgZeQTi-VbfUOkDHQFA/zh-cn_image_0000002805987966.png) 
 
 | indianred  | #cd5c5c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/apSsErwsSaqK4oSrPBgRWg/zh-cn_image_0000002834467657.png) 
 
 | indigo  | #4b0082  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/sgkKtAuET0imjyiOmEjAHw/zh-cn_image_0000002806147904.png) 
 
 | ivory  | #fffff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/gCxCYQJiSh2sZKrsFd6qvA/zh-cn_image_0000002834387659.png) 
 
 | khaki  | #f0e68c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/ctzCAfXPQ4KCfK0ukcWLvQ/zh-cn_image_0000002805987968.png) 
 
 | lavender  | #e6e6fa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/P0c24bEuTTO5zSej4EuLuw/zh-cn_image_0000002834467659.png) 
 
 | lavenderblush  | #fff0f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/ZI7BzwOpQCWKwmbbIMo-iA/zh-cn_image_0000002806147906.png) 
 
 | lawngreen  | #7cfc00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/kk_ySHbGTHS2rbC9fRB5FA/zh-cn_image_0000002834387661.png) 
 
 | lemonchiffon  | #fffacd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/ELU6JgtcQqyZC7Ax3U4sHQ/zh-cn_image_0000002805987970.png) 
 
 | lightblue  | #add8e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/dBCiUHWvTGmg_e87_DWT5A/zh-cn_image_0000002834467661.png) 
 
 | lightcoral  | #f08080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/JJZVnunxSr6S8h4dxlc7-w/zh-cn_image_0000002806147908.png) 
 
 | lightcyan  | #e0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/eyqTmD59TGuYf8v73r6W8Q/zh-cn_image_0000002834387663.png) 
 
 | lightgoldenrodyellow  | #fafad2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/WosHqlUbRR6s9uJNF48S_Q/zh-cn_image_0000002805987972.png) 
 
 | lightgray  | #d3d3d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/QqnPPvMOTomQuyrpq0_aTg/zh-cn_image_0000002834467663.png) 
 
 | lightgreen  | #90ee90  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/wCqcR1pHRsSdFelAby0skA/zh-cn_image_0000002806147910.png) 
 
 | lightpink  | #ffb6c1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/51TSeeKxRtWYs_ueNhGBJw/zh-cn_image_0000002834387665.png) 
 
 | lightsalmon  | #ffa07a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/8ftJotq7SPKUffCjLmR3Tg/zh-cn_image_0000002805987974.png) 
 
 | lightseagreen  | #20b2aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/dIEyNIswQNq9Y5aGFv7VSg/zh-cn_image_0000002834467665.png) 
 
 | lightskyblue  | #87cefa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/Q9x3UN1uSTOAoQdNXdProw/zh-cn_image_0000002806147912.png) 
 
 | lightslategray  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/OlXO4RiKRliHJieRGML6jA/zh-cn_image_0000002834387667.png) 
 
 | lightslategrey  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/qXE8P5ivRR6c3adEGUUpYg/zh-cn_image_0000002805987976.png) 
 
 | lightsteelblue  | #b0c4de  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/Ig6cqiGZSgCe4IL8kMCpRQ/zh-cn_image_0000002834467667.png) 
 
 | lightyellow  | #ffffe0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/3MCHe0pgT62hn1dXVPqEdQ/zh-cn_image_0000002806147914.png) 
 
 | lime  | #00ff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/ZdJSxOFuRZi0mxyNYpIc9A/zh-cn_image_0000002834387669.png) 
 
 | limegreen  | #32cd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/5N4w1Re7SgS0bjJ6prBj8g/zh-cn_image_0000002805987978.png) 
 
 | linen  | #faf0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/qr8fewr_Qu6dAIZIrvu_Ow/zh-cn_image_0000002834467669.png) 
 
 | magenta  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/aDvtcC_VRzC9wylZTCsl0Q/zh-cn_image_0000002806147916.png) 
 
 | maroon  | #800000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/7xCPNnx7Q0mtDccF-LXhXg/zh-cn_image_0000002834387671.png) 
 
 | mediumaquamarine  | #66cdaa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/RlgZkqphRheHMhWjIzWnIA/zh-cn_image_0000002805987980.png) 
 
 | mediumblue  | #0000cd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/xERYf-6NSKiNpcF5sFt4eA/zh-cn_image_0000002834467671.png) 
 
 | mediumorchid  | #ba55d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/sOhNEZdWTcmWNxQIdNidJg/zh-cn_image_0000002806147918.png) 
 
 | mediumpurple  | #9370db  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/miFQyc8NRBGWj65Z0RBuMw/zh-cn_image_0000002834387673.png) 
 
 | mediumseagreen  | #3cb371  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/QArSIqtkQ3O3SL-UiRB3AQ/zh-cn_image_0000002805987982.png) 
 
 | mediumslateblue  | #7b68ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/f-UspY4lQ7ecXYFd8CksZg/zh-cn_image_0000002834467673.png) 
 
 | mediumspringgreen  | #00fa9a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/sscxtgETTtKpdLp-cDiGnA/zh-cn_image_0000002806147920.png) 
 
 | mediumturquoise  | #48d1cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/YwKCNJHuQUWKKB4QYK5TdA/zh-cn_image_0000002834387675.png) 
 
 | mediumvioletred  | #c71585  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/NBuyV70TQkyT7FVEqXW1hg/zh-cn_image_0000002805987984.png) 
 
 | midnightblue  | #191970  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/HwQvtuoVSv-y-lDPDiaJAg/zh-cn_image_0000002834467675.png) 
 
 | mintcream  | #f5fffa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/8dB_0VztROivT7V10mQ2-Q/zh-cn_image_0000002806147922.png) 
 
 | mistyrose  | #ffe4e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/XPSEZ4sqQemfTD3VMk57gQ/zh-cn_image_0000002834387677.png) 
 
 | moccasin  | #ffe4b5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/12EJ4IhJRreMkBO0cMwiNA/zh-cn_image_0000002805987986.png) 
 
 | navajowhite  | #ffdead  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/_ZnXBJQxQ6WeFxZ0iHG1Zw/zh-cn_image_0000002834467677.png) 
 
 | navy  | #000080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/gGRTOqjTQ-mkRNywsj8kTA/zh-cn_image_0000002806147924.png) 
 
 | oldlace  | #fdf5e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/SejXYldaS1u8E_hnEVmSQA/zh-cn_image_0000002834387679.png) 
 
 | olive  | #808000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/XrebjURlTOeFA2nIkty2OA/zh-cn_image_0000002805987988.png) 
 
 | olivedrab  | #6b8e23  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/yatJgDZ4TRujYLc9RJB3Uw/zh-cn_image_0000002834467679.png) 
 
 | orange  | #ffa500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/4QxoDLE1StS4IreaTHPxng/zh-cn_image_0000002806147926.png) 
 
 | orangered  | #ff4500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/ZKvaXT-2Tu6zleFFo6-QxQ/zh-cn_image_0000002834387681.png) 
 
 | orchid  | #da70d6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/T28Uc2vnRjSQbJUphbiMtg/zh-cn_image_0000002805987990.png) 
 
 | palegoldenrod  | #eee8aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/3hTd-60WRuaF9lg5gl86Qw/zh-cn_image_0000002834467681.png) 
 
 | palegreen  | #98fb98  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/KKAXjRJYRjmRC-bx6t6alw/zh-cn_image_0000002806147928.png) 
 
 | paleturquoise  | #afeeee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/On00UNFbSgO-CzibIvSD3w/zh-cn_image_0000002834387683.png) 
 
 | palevioletred  | #db7093  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/W4Y9XIrlR5CzjcBC12VbGg/zh-cn_image_0000002805987992.png) 
 
 | papayawhip  | #ffefd5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/49X89MhOQxSNHF8X3lCglg/zh-cn_image_0000002834467683.png) 
 
 | peachpuff  | #ffdab9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/tEGdlFMaR7K09EARHTdx3Q/zh-cn_image_0000002806147930.png) 
 
 | peru  | #cd853f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/xbQTUn6WTMeiO-VTO3mlFA/zh-cn_image_0000002834387685.png) 
 
 | pink  | #ffc0cb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/6ej-406iR4aIU-t1yf5JhA/zh-cn_image_0000002805987994.png) 
 
 | plum  | #dda0dd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/-8vMH5A_RCaQa_g1KWrwOQ/zh-cn_image_0000002834467685.png) 
 
 | powderblue  | #b0e0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/m-i-k85tRAqzwx007NXYtw/zh-cn_image_0000002806147932.png) 
 
 | purple  | #800080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/d_i9FQcYQw2qSeUaR7Twuw/zh-cn_image_0000002834387687.png) 
 
 | rebeccapurple  | #663399  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/0FZMNbfMTdiffBJ1UoDCOw/zh-cn_image_0000002805987996.png) 
 
 | red  | #ff0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/ojU0eBaIQmW6TKRF0QcUFg/zh-cn_image_0000002834467687.png) 
 
 | rosybrown  | #bc8f8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/G40qYx5LR_6YDhDQRMD5_A/zh-cn_image_0000002806147934.png) 
 
 | royalblue  | #4169e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/-KgYPy_hR1uf_xORAQH-AA/zh-cn_image_0000002834387689.png) 
 
 | saddlebrown  | #8b4513  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/O9auWmYxR9i0onKrBKs_hg/zh-cn_image_0000002805987998.png) 
 
 | salmon  | #fa8072  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/nt9RBN5xScqYoxsWCRUyUg/zh-cn_image_0000002834467689.png) 
 
 | sandybrown  | #f4a460  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/f9ogolbsQL-3p5Sa0WueRA/zh-cn_image_0000002806147936.png) 
 
 | seagreen  | #2e8b57  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/zNNVOLVNR7aQV4y-AJ-kKg/zh-cn_image_0000002834387691.png) 
 
 | seashell  | #fff5ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/DehFCDGhQ5mwp-nRirPl6w/zh-cn_image_0000002805988000.png) 
 
 | sienna  | #a0522d  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/BWD0LrZRRsqciS_RKFJe5w/zh-cn_image_0000002834467691.png) 
 
 | silver  | #c0c0c0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/Vn3leyjXQ1CcUaY7KwuA7w/zh-cn_image_0000002806147938.png) 
 
 | skyblue  | #87ceeb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/pktZvrpCR0OVxD97Ckr1qQ/zh-cn_image_0000002834387693.png) 
 
 | slateblue  | #6a5acd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/XygTeTnITUmggRQ4FS9HHA/zh-cn_image_0000002805988002.png) 
 
 | slategray  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/edlAlY-uToqA2OAd9C5NEw/zh-cn_image_0000002834467693.png) 
 
 | slategrey  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/6a5ugxXKSuC6PP1yK3XplA/zh-cn_image_0000002806147940.png) 
 
 | snow  | #fffafa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/_GNH6TBCS06IQGgmMP-vbQ/zh-cn_image_0000002834387695.png) 
 
 | springgreen  | #00ff7f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/XQtxGgJiRla5GwBdO78c-g/zh-cn_image_0000002805988004.png) 
 
 | steelblue  | #4682b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/e5oe4vPJRqm6Bw7GcgJzYg/zh-cn_image_0000002834467695.png) 
 
 | tan  | #d2b48c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/-NArFLLdQAasTK-dp0HvTQ/zh-cn_image_0000002806147942.png) 
 
 | teal  | #008080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/zInEka5GSQq4yrAsVDlBOg/zh-cn_image_0000002834387697.png) 
 
 | thistle  | #d8bfd8  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/I3EJMED0Rcq7vMEG6M55iQ/zh-cn_image_0000002805988006.png) 
 
 | tomato  | #ff6347  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/znHOksW3SW-iM6N3mHBmXg/zh-cn_image_0000002834467697.png) 
 
 | turquoise  | #40e0d0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/IjajTMPPTMS4L0PwS829SA/zh-cn_image_0000002806147944.png) 
 
 | violet  | #ee82ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/YGUSv6M0Q6uN2nxfUMDVRA/zh-cn_image_0000002834387699.png) 
 
 | wheat  | #f5deb3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/FJWcocO7Txuq_q7VXHPsMQ/zh-cn_image_0000002805988008.png) 
 
 | white  | #ffffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/gWFPHc9pQGSKlw-IpMJH-w/zh-cn_image_0000002834467699.png) 
 
 | whitesmoke  | #f5f5f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/unjO6ql1QemxRpF9rpwLww/zh-cn_image_0000002806147946.png) 
 
 | yellow  | #ffff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/uYJxNhtYSLa5pbEHDQiOsQ/zh-cn_image_0000002834387701.png) 
 
 | yellowgreen  | #9acd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/wYfD__ZmS5eU1hxWC29Szw/zh-cn_image_0000002805988010.png)
