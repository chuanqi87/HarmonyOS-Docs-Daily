[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-service-widget-appendix-types)

[]()[]()  
# 数据类型说明
 

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/5CUtOSbvRPmcxQ9Ie-wMgA/note_3.0-zh-cn.png) 
 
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
  
 | aliceblue  | #f0f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/NVAOzaWySz2Ayd8MxcqTpw/zh-cn_image_0000002810366576.png) 
 
 | antiquewhite  | #faebd7  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/oo3Pb2mtRzibKeXE4jeF-g/zh-cn_image_0000002838526475.png) 
 
 | aqua  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/0vImA3w7QCSdhphDir81hg/zh-cn_image_0000002810526572.png) 
 
 | aquamarine  | #7fffd4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/iWE-AkzGQR2K1CjT7R-YQQ/zh-cn_image_0000002838486505.png) 
 
 | azure  | #f0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/0mVZoD_OR7C6jDDIWOYShA/zh-cn_image_0000002810366578.png) 
 
 | beige  | #f5f5dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/ZA0NrUf4RAadEVHJCWuLHA/zh-cn_image_0000002838526477.png) 
 
 | bisque  | #ffe4c4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/wi4LC1pQRRWLv4MgLKe3wg/zh-cn_image_0000002810526574.png) 
 
 | black  | #000000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/uM52x-qrQoK3CZCzRy1KGQ/zh-cn_image_0000002838486507.png) 
 
 | blanchedalmond  | #ffebcd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/uq_slwwQTwukKRp8mBX0rA/zh-cn_image_0000002810366580.png) 
 
 | blue  | #0000ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/6Z55i4U-RYGTP2Aqvq1uyQ/zh-cn_image_0000002838526479.png) 
 
 | blueviolet  | #8a2be2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/c-jUCJ4YQjykuKk63Wdy5Q/zh-cn_image_0000002810526576.png) 
 
 | brown  | #a52a2a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/2xG5YYD_SL2K0q-EQ3sqqw/zh-cn_image_0000002838486509.png) 
 
 | burlywood  | #deb887  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/jlr0r2C7S1m0I4ICHUeJSQ/zh-cn_image_0000002810366582.png) 
 
 | cadetblue  | #5f9ea0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/HwR1H2heSV2Gk7jLVIjoyQ/zh-cn_image_0000002838526481.png) 
 
 | chartreuse  | #7fff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/E3X31acySuO_NYehMkLKgA/zh-cn_image_0000002810526578.png) 
 
 | chocolate  | #d2691e  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/FM3kXgfHRge4UxKZqcQQrQ/zh-cn_image_0000002838486511.png) 
 
 | coral  | #ff7f50  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/WFOAE-hvRHyLDCaam64_-Q/zh-cn_image_0000002810366584.png) 
 
 | cornflowerblue  | #6495ed  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/uX7HOrj3TPytPx4HZALLJg/zh-cn_image_0000002838526483.png) 
 
 | cornsilk  | #fff8dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/eVim1EfuT-qFJPG8tnOclg/zh-cn_image_0000002810526580.png) 
 
 | crimson  | #dc143c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/GCJhMRVzTrWy8xlvgI9uTA/zh-cn_image_0000002838486513.png) 
 
 | cyan  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/yqOcvonRQTKcxnJ0qoK51w/zh-cn_image_0000002810366586.png) 
 
 | darkblue  | #00008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/4Jpp4QL8QXy_ovI0UADQOg/zh-cn_image_0000002838526485.png) 
 
 | darkcyan  | #008b8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/p4d1Pb1lRweQF60acbdwiQ/zh-cn_image_0000002810526582.png) 
 
 | darkgoldenrod  | #b8860b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/qDWF24jbQDOYBZdMjZSxdg/zh-cn_image_0000002838486515.png) 
 
 | darkgray  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/iJHMtqnxReiRDBbPDtovAA/zh-cn_image_0000002810366588.png) 
 
 | darkgreen  | #006400  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/v-KZGpCaQX64Xp4B0yg_5Q/zh-cn_image_0000002838526487.png) 
 
 | darkgrey  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/da2GOmzbSCCLvm8IVKIiiA/zh-cn_image_0000002810526584.png) 
 
 | darkkhaki  | #bdb76b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/Ypcll0VzTOavs-ESnsxFyg/zh-cn_image_0000002838486517.png) 
 
 | darkmagenta  | #8b008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/-Zou2ELFSjS_v6ATBwv1eA/zh-cn_image_0000002810366590.png) 
 
 | darkolivegreen  | #556b2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/HyGiGB1XRhagdJgBIb1xpA/zh-cn_image_0000002838526489.png) 
 
 | darkorange  | #ff8c00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/-wpYhbneS6CZXMjTDsOQbw/zh-cn_image_0000002810526586.png) 
 
 | darkorchid  | #9932cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/XrVrYkfKT3qBOna0P7ccEg/zh-cn_image_0000002838486519.png) 
 
 | darkred  | #8b0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/SMuZetFKTNiL8nsxIXTPEg/zh-cn_image_0000002810366592.png) 
 
 | darksalmon  | #e9967a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/4YE33O3SSyuCXGvfPhvvfQ/zh-cn_image_0000002838526491.png) 
 
 | darkseagreen  | #8fbc8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/vimRfGjsS8u0rqajS4eg7Q/zh-cn_image_0000002810526588.png) 
 
 | darkslateblue  | #483d8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/RzwSEGU9T2af6JAqsfJ6wg/zh-cn_image_0000002838486521.png) 
 
 | darkslategray  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/HitqBTpsTRGaHQuheqnvGA/zh-cn_image_0000002810366594.png) 
 
 | darkslategrey  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/FOHMlWk4TBadk_MbNkkHOA/zh-cn_image_0000002838526493.png) 
 
 | darkturquoise  | #00ced1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/B-oot94kQjybrsIZ6_y5sQ/zh-cn_image_0000002810526590.png) 
 
 | darkviolet  | #9400d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/i8AqFZBYQO-KlK1IrDs3Ww/zh-cn_image_0000002838486523.png) 
 
 | deeppink  | #ff1493  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/YDx4vEboT9qnkkJNrbcpDA/zh-cn_image_0000002810366596.png) 
 
 | deepskyblue  | #00bfff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/zrmWmM0ARrOctBTEryc9cQ/zh-cn_image_0000002838526495.png) 
 
 | dimgray  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/71wwQSYsQL-KYUO9dLtBEw/zh-cn_image_0000002810526592.png) 
 
 | dimgrey  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/yj9WDF8bTbmNM2QIXJTuEA/zh-cn_image_0000002838486525.png) 
 
 | dodgerblue  | #1e90ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/34sqzNtxQpuDD_e0JHIrcQ/zh-cn_image_0000002810366598.png) 
 
 | firebrick  | #b22222  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/Aa0A8_zTS6GSIGqqEx-5wg/zh-cn_image_0000002838526497.png) 
 
 | floralwhite  | #fffaf0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/T8v3TF8kSzugF-tSMEODgQ/zh-cn_image_0000002810526594.png) 
 
 | forestgreen  | #228b22  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/zdv7RCmqSRqql2dDLq7nsQ/zh-cn_image_0000002838486527.png) 
 
 | fuchsia  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/iC-Ez8ntTo-_KG_IRLuzMA/zh-cn_image_0000002810366600.png) 
 
 | gainsboro  | #dcdcdc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/1n8pDm67SlK47hi6u9WKSw/zh-cn_image_0000002838526499.png) 
 
 | ghostwhite  | #f8f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/IIeRsbnOQymgu8PiGas6_Q/zh-cn_image_0000002810526596.png) 
 
 | gold  | #ffd700  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/bdjEnLx0Sf-LgYhkIT0Scw/zh-cn_image_0000002838486529.png) 
 
 | goldenrod  | #daa520  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/rprxRLv6QouFiCfpXUMvbw/zh-cn_image_0000002810366602.png) 
 
 | gray  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/Y0zaqtUTT6KsHJOVBh1HSA/zh-cn_image_0000002838526501.png) 
 
 | green  | #008000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/rxZe7-0TSUW0NqTZXcRMiw/zh-cn_image_0000002810526598.png) 
 
 | greenyellow  | #adff2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/Omnct7myTHi9HZp9N-MWNA/zh-cn_image_0000002838486531.png) 
 
 | grey  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/odHlrZPSRjet8D8yb5oV_Q/zh-cn_image_0000002810366604.png) 
 
 | honeydew  | #f0fff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/PbTN8LtdSw-teTzmJJpR9A/zh-cn_image_0000002838526503.png) 
 
 | hotpink  | #ff69b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/aUr7hqGtSEeiAmyPBFqOuQ/zh-cn_image_0000002810526600.png) 
 
 | indianred  | #cd5c5c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/_nlmk2toTFK7n-lgT0cH0w/zh-cn_image_0000002838486533.png) 
 
 | indigo  | #4b0082  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/H-ucUQWGQ42AglXQFStIiQ/zh-cn_image_0000002810366606.png) 
 
 | ivory  | #fffff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/IVrmbRPoS7a2DC8OjJAbyw/zh-cn_image_0000002838526505.png) 
 
 | khaki  | #f0e68c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/YYLpZRDQSaiCDuZLepsJzw/zh-cn_image_0000002810526602.png) 
 
 | lavender  | #e6e6fa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/uFoqej7vQXGPaktoUl56eA/zh-cn_image_0000002838486535.png) 
 
 | lavenderblush  | #fff0f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/4CAB-ncsRAGrDLIJR3zNbw/zh-cn_image_0000002810366608.png) 
 
 | lawngreen  | #7cfc00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/z8moia9gQYWOOHqlA4jdEg/zh-cn_image_0000002838526507.png) 
 
 | lemonchiffon  | #fffacd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/TzbLp29oRGSPiquUjELIjQ/zh-cn_image_0000002810526604.png) 
 
 | lightblue  | #add8e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/eYg0NZkbQeufHe9tGmKcSQ/zh-cn_image_0000002838486537.png) 
 
 | lightcoral  | #f08080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/KmOqEg5yQiqVqdbJsMmn1Q/zh-cn_image_0000002810366610.png) 
 
 | lightcyan  | #e0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/KfP5A0BDSdKCRdlN2pELOg/zh-cn_image_0000002838526509.png) 
 
 | lightgoldenrodyellow  | #fafad2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/n5XvrUWiSJWxleFcTIodLA/zh-cn_image_0000002810526606.png) 
 
 | lightgray  | #d3d3d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/vQnXUOusQmaN9hJPeZ667g/zh-cn_image_0000002838486539.png) 
 
 | lightgreen  | #90ee90  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/M4sirNFRSiCrlh7g1Za3Cg/zh-cn_image_0000002810366612.png) 
 
 | lightpink  | #ffb6c1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/gALaw3A-SvaiMFQsDlU5Cw/zh-cn_image_0000002838526511.png) 
 
 | lightsalmon  | #ffa07a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/DS88P8UBQKCJWO08QyTcWg/zh-cn_image_0000002810526608.png) 
 
 | lightseagreen  | #20b2aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/8O2V4SteT92a6ZmPC-2Zkw/zh-cn_image_0000002838486541.png) 
 
 | lightskyblue  | #87cefa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/_UxKtCdDRrqDzWDiIcX3AA/zh-cn_image_0000002810366614.png) 
 
 | lightslategray  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/cXTiMrT4TnS8xFuruUJ6uQ/zh-cn_image_0000002838526513.png) 
 
 | lightslategrey  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/9jPEJGpkR5CVCoRNKjSq5Q/zh-cn_image_0000002810526610.png) 
 
 | lightsteelblue  | #b0c4de  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/qFKM27KcSP65NadARAd-Hw/zh-cn_image_0000002838486543.png) 
 
 | lightyellow  | #ffffe0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/awjIbMuuSQ6eK24e5C52zQ/zh-cn_image_0000002810366616.png) 
 
 | lime  | #00ff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/vnS2_sYlTlq6FJ5jYA2uFg/zh-cn_image_0000002838526515.png) 
 
 | limegreen  | #32cd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/7hXdvcA9TuyGLpT0mmY5TQ/zh-cn_image_0000002810526612.png) 
 
 | linen  | #faf0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/tZ7oSBSVRpinRNARusSfbQ/zh-cn_image_0000002838486545.png) 
 
 | magenta  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/1vSHnJ_iTxiMwCn-tYl3Jg/zh-cn_image_0000002810366618.png) 
 
 | maroon  | #800000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/2oKgSrRDTteKj5aL5a2mKQ/zh-cn_image_0000002838526517.png) 
 
 | mediumaquamarine  | #66cdaa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/hOtw-YouQteTZu18SiopTA/zh-cn_image_0000002810526614.png) 
 
 | mediumblue  | #0000cd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/2CszgTMlQ1W_AEZ-Fog8Sg/zh-cn_image_0000002838486547.png) 
 
 | mediumorchid  | #ba55d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/s9rF2KjcQZ27MTbhADu3IQ/zh-cn_image_0000002810366620.png) 
 
 | mediumpurple  | #9370db  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/0fcEIJuUQzW0swK_xhDmKg/zh-cn_image_0000002838526519.png) 
 
 | mediumseagreen  | #3cb371  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/gF-uulcnSUSw0tLl9m5thg/zh-cn_image_0000002810526616.png) 
 
 | mediumslateblue  | #7b68ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/HYPhGckTSEWZkjOj0gAmmw/zh-cn_image_0000002838486549.png) 
 
 | mediumspringgreen  | #00fa9a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/v8AUaZnJSMmUpu-JHWyE-Q/zh-cn_image_0000002810366622.png) 
 
 | mediumturquoise  | #48d1cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/Co1z-QenQg-QyaDEHLUchA/zh-cn_image_0000002838526521.png) 
 
 | mediumvioletred  | #c71585  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/4VHjV8SQTXWVUcmAYbAKWQ/zh-cn_image_0000002810526618.png) 
 
 | midnightblue  | #191970  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/pxmSkd3nRMiSwC36210nKQ/zh-cn_image_0000002838486551.png) 
 
 | mintcream  | #f5fffa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/qNaP1tmSSjGZiPH1-vekZw/zh-cn_image_0000002810366624.png) 
 
 | mistyrose  | #ffe4e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/5n0bhOknQjaweOHWUn7Qpg/zh-cn_image_0000002838526523.png) 
 
 | moccasin  | #ffe4b5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/9H507M8GQkG8LmE3smfQ_g/zh-cn_image_0000002810526620.png) 
 
 | navajowhite  | #ffdead  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/IUE_jq8bTo-lmjZ5KDcJVw/zh-cn_image_0000002838486553.png) 
 
 | navy  | #000080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/JZzjlHhnQrey-TNQdv5Q3Q/zh-cn_image_0000002810366626.png) 
 
 | oldlace  | #fdf5e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/Z_FnTjumRZy9p5ZBf2AIhw/zh-cn_image_0000002838526525.png) 
 
 | olive  | #808000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/icV2fA9tQo-vOsTGWwj83g/zh-cn_image_0000002810526622.png) 
 
 | olivedrab  | #6b8e23  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/mY0PLNQ9Rx-xjLOpKcrueQ/zh-cn_image_0000002838486555.png) 
 
 | orange  | #ffa500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/lAJ1SQyiRkuoTe5d-I8KZA/zh-cn_image_0000002810366628.png) 
 
 | orangered  | #ff4500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/2kpxOPnzSrK2GfvDmkh-Ng/zh-cn_image_0000002838526527.png) 
 
 | orchid  | #da70d6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/pCLoRDgXTFK0rAiYF674dw/zh-cn_image_0000002810526624.png) 
 
 | palegoldenrod  | #eee8aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/2LR2YcIKRZCXJ91GvnzZ0g/zh-cn_image_0000002838486557.png) 
 
 | palegreen  | #98fb98  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/bD0XvpdiQD-YHFgi67764A/zh-cn_image_0000002810366630.png) 
 
 | paleturquoise  | #afeeee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/8lUgby8DRrWmCtVmJls9tQ/zh-cn_image_0000002838526529.png) 
 
 | palevioletred  | #db7093  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/Z-0upO9mT86jo_K69i71cg/zh-cn_image_0000002810526626.png) 
 
 | papayawhip  | #ffefd5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/pa2b3QRnTSGHRAu_AVboXw/zh-cn_image_0000002838486559.png) 
 
 | peachpuff  | #ffdab9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/T5CDFroBS2C0xONexjq_1A/zh-cn_image_0000002810366632.png) 
 
 | peru  | #cd853f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/ob3u-e7EQH-ROCEkL118Vg/zh-cn_image_0000002838526531.png) 
 
 | pink  | #ffc0cb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/D5nDmR2qTISUwG20FQ5A2A/zh-cn_image_0000002810526628.png) 
 
 | plum  | #dda0dd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/im8kAlSqSSqhVsFRKg-omA/zh-cn_image_0000002838486561.png) 
 
 | powderblue  | #b0e0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/12AcUEBOTguWCNHZLnAlSw/zh-cn_image_0000002810366634.png) 
 
 | purple  | #800080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/nC_aOCYERFSrf-N3HM2ekw/zh-cn_image_0000002838526533.png) 
 
 | rebeccapurple  | #663399  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/NDF3BW7-QWCkrHIuPX6hhA/zh-cn_image_0000002810526630.png) 
 
 | red  | #ff0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/WqyJKo6RRR6QsPhljv8eeg/zh-cn_image_0000002838486563.png) 
 
 | rosybrown  | #bc8f8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/LCdPbxG0TnKM9nd8BwgCVw/zh-cn_image_0000002810366636.png) 
 
 | royalblue  | #4169e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/LL_E62maSb2X8IqY0FXG1Q/zh-cn_image_0000002838526535.png) 
 
 | saddlebrown  | #8b4513  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/-0Ig7wylQrKS9r2MvqiOkA/zh-cn_image_0000002810526632.png) 
 
 | salmon  | #fa8072  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/TGFA1fyWTzC_uIB522wJRg/zh-cn_image_0000002838486565.png) 
 
 | sandybrown  | #f4a460  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/SPvC0hooSjGpLoohE57Qjw/zh-cn_image_0000002810366638.png) 
 
 | seagreen  | #2e8b57  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/KRHHh6bMQveyz0sSqo8hhw/zh-cn_image_0000002838526537.png) 
 
 | seashell  | #fff5ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/5EnB80_tQJynswR8bzaqfw/zh-cn_image_0000002810526634.png) 
 
 | sienna  | #a0522d  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/KAUKsHIJTOyVoPNbAqCDJA/zh-cn_image_0000002838486567.png) 
 
 | silver  | #c0c0c0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/Tb1jA1MSSHSNA1FSH_kFDA/zh-cn_image_0000002810366640.png) 
 
 | skyblue  | #87ceeb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/g1ngyYXRR0SGDxhWE4YlRA/zh-cn_image_0000002838526539.png) 
 
 | slateblue  | #6a5acd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/RO09h16LSrmvQD8-rvHdcQ/zh-cn_image_0000002810526636.png) 
 
 | slategray  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/D0D80Om0TuWg8w84H7Ieqg/zh-cn_image_0000002838486569.png) 
 
 | slategrey  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/2HUgt2l0SoWw-V-xZNEXvg/zh-cn_image_0000002838486569.png) 
 
 | snow  | #fffafa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/WwleYFP2Rt2TZHNVKUuG1Q/zh-cn_image_0000002810366642.png) 
 
 | springgreen  | #00ff7f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/rf-jJ7PLQY6MUHbCySYBbw/zh-cn_image_0000002838526541.png) 
 
 | steelblue  | #4682b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/PqQWEw37RXKYO0jFQWOIMw/zh-cn_image_0000002810526638.png) 
 
 | tan  | #d2b48c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/wEy1sNFCRVqsKJN5vSuumA/zh-cn_image_0000002838486571.png) 
 
 | teal  | #008080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/HZfO8oKrQRCf0gkPjBM0eA/zh-cn_image_0000002810366644.png) 
 
 | thistle  | #d8bfd8  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/kWCTuOY5RfK-A1DrsM7BCg/zh-cn_image_0000002838526543.png) 
 
 | tomato  | #ff6347  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/XR8O3lPVSHuUJpZcLnMu_A/zh-cn_image_0000002810526640.png) 
 
 | turquoise  | #40e0d0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/FJHrOv1zSqKXBTfIlekHjQ/zh-cn_image_0000002838486573.png) 
 
 | violet  | #ee82ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/-z6cg4hlR-GERL-5dzxuhg/zh-cn_image_0000002810366646.png) 
 
 | wheat  | #f5deb3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/ZCkHTd3TRCCm41iMuEayQw/zh-cn_image_0000002838526545.png) 
 
 | white  | #ffffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/wFJQad9OQRqyQ0NAWGpZOw/zh-cn_image_0000002810526642.png) 
 
 | whitesmoke  | #f5f5f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/SQg-7_nhRSygJ1uuYnnl4A/zh-cn_image_0000002838486575.png) 
 
 | yellow  | #ffff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/cSzlQ01QQpqxADqcL6FOzA/zh-cn_image_0000002810366648.png) 
 
 | yellowgreen  | #9acd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/rr-ugEN_Rni7YlZNJ679Jg/zh-cn_image_0000002838526547.png)
