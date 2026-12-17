[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-lite-common-styles)

[]()[]()  
# 通用样式
 

组件普遍支持的可以在style或css中设置组件外观样式。
  


 | 名称  | 类型  | 默认值  | 必填  | 描述 
  
 | width  | <length> | <percentage>5+  | -  | 否  | 
设置组件自身的宽度。
 
未设置时组件宽度默认为0。
  
 
 | height  | <length> | <percentage>5+  | -  | 否  | 
设置组件自身的高度。
 
未设置时组件高度默认为0。
  
 
 | padding  | <length>  | 0  | 否  | 
使用简写属性设置所有的内边距属性。
 
  该属性可以有1到4个值：
 
- 指定一个值时，该值指定四个边的内边距。
 
- 指定两个值时，第一个值指定上下两边的内边距，第二个指定左右两边的内边距。
 
- 指定三个值时，第一个指定上边的内边距，第二个指定左右两边的内边距，第三个指定下边的内边距。
 
- 指定四个值时分别为上、右、下、左边的内边距（顺时针顺序）。
  
 
 | padding-[left|top|right|bottom]  | <length>  | 0  | 否  | 设置左、上、右、下内边距属性。 
 
 | margin  | <length> | <percentage>5+  | 0  | 否  | 
使用简写属性设置所有的外边距属性，该属性可以有1到4个值。
 
- 只有一个值时，这个值会被指定给全部的四个边。
 
- 两个值时，第一个值被匹配给上和下，第二个值被匹配给左和右。
 
- 三个值时，第一个值被匹配给上，第二个值被匹配给左和右，第三个值被匹配给下。
 
- 四个值时，会依次按上、右、下、左的顺序匹配 (即顺时针顺序)。
  
 
 | margin-[left|top|right|bottom]  | <length> | <percentage>5+  | 0  | 否  | 设置左、上、右、下外边距属性。 
 
 | border-width  | <length>  | 0  | 否  | 使用简写属性设置元素的所有边框宽度。 
 
 | border-color  | <color>  | black  | 否  | 使用简写属性设置元素的所有边框颜色。 
 
 | border-radius  | <length>  | -  | 否  | border-radius属性是设置元素的外边框圆角半径。 
 
 | background-color  | <color>  | -  | 否  | 设置背景颜色。 
 
 | opacity5+  | number  | 1  | 否  | 元素的透明度，取值范围为0到1，1表示为不透明，0表示为完全透明。 
 
 | display  | string  | flex  | 否  | 
确定一个元素所产生的框的类型，可选值为：
 
- flex：弹性布局。
 
- none：不渲染此元素。
  
 
 | [left|top]  | <length> | <percentage>6+  | -  | 否  | 
left|top确定元素的偏移位置。
 
- left属性规定元素的左边缘。该属性定义了定位元素左外边距边界与其包含块左边界之间的偏移。
 
- top属性规定元素的顶部边缘。该属性定义了一个定位元素的上外边距边界与其包含块上边界之间的偏移。
  
  
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/N_5Ga8kZTBaXlPRCMBTEcg/note_3.0-zh-cn.png) 
 
通用样式都不是必填项。
  
 目前，样式支持的颜色格式如下：
  

- 
rgb(255, 255, 255)
  

- 
rgba(255, 255, 255, 1.0)
  

- 
HEX格式：#rrggbb，#aarrggbb
  

- 
枚举格式：black，white等，详见 表1 当前支持的颜色枚举。Script脚本中不支持枚举格式。
  

  

 
 表1 当前支持的颜色枚举
  


 | 枚举名称  | 对应颜色  | 颜色 
  
 | aliceblue  | #f0f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/srHjp6fKTyigTg6r-PPJiA/zh-cn_image_0000002834387703.png) 
 
 | antiquewhite  | #faebd7  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/kkri9Oo-RqylSQ4iLlGFiw/zh-cn_image_0000002805988012.png) 
 
 | aqua  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/WIag9pvoTHS_FcF7ds2mWA/zh-cn_image_0000002834467703.png) 
 
 | aquamarine  | #7fffd4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/eAXj98e0RFy60yj-qAh3dQ/zh-cn_image_0000002806147950.png) 
 
 | azure  | #f0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/IlEgyBEkTHCsYndiXyAbcA/zh-cn_image_0000002834387705.png) 
 
 | beige  | #f5f5dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/pKG5paEnQaacWoWUi4EUIg/zh-cn_image_0000002805988014.png) 
 
 | bisque  | #ffe4c4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/oQbSVdV5Sy26hxsqeD1PLQ/zh-cn_image_0000002834467705.png) 
 
 | black  | #000000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/mafpr4DYRrGr6bu0sQrGHw/zh-cn_image_0000002806147952.png) 
 
 | blanchedalmond  | #ffebcd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/QKEkfkEySK-YNx8htRJdAg/zh-cn_image_0000002834387707.png) 
 
 | blue  | #0000ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/iid0VGqZQ0mlYjuZbG_v_w/zh-cn_image_0000002805988016.png) 
 
 | blueviolet  | #8a2be2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/iZq14uA2QLqOiEB4XL8Aug/zh-cn_image_0000002834467707.png) 
 
 | brown  | #a52a2a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/E38Th8o_T528smnw01R3-Q/zh-cn_image_0000002806147954.png) 
 
 | burlywood  | #deB887  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/xoeYJhI5SiSgXbR-OREyIQ/zh-cn_image_0000002834387709.png) 
 
 | cadetblue  | #5f9ea0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/PPC8VkFZQgSbZry6zM9NKQ/zh-cn_image_0000002805988018.png) 
 
 | chartreuse  | #7fff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/UVGmJ07aTguS7Gj_ZUCVfA/zh-cn_image_0000002834467709.png) 
 
 | chocolate  | #d2691e  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/5apPRMtLRiayUFLEiLa_1g/zh-cn_image_0000002806147956.png) 
 
 | coral  | #ff7f50  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/C_FamaMPTceGTNNYAjzT_w/zh-cn_image_0000002834387711.png) 
 
 | cornflowerblue  | #6495ed  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/yqnGMKgoQIu2ONumoc6Q7g/zh-cn_image_0000002805988020.png) 
 
 | cornsilk  | #fff8dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/UH30N228R2mndybRJit_ng/zh-cn_image_0000002834467711.png) 
 
 | crimson  | #dc143c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/nnV5nygTRWq5lA7WSe7JEg/zh-cn_image_0000002806147958.png) 
 
 | cyan  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/SwZg6ap9TaGJZmsUHxNisQ/zh-cn_image_0000002834387713.png) 
 
 | darkblue  | #00008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/aweuar7sR5qgk8UHQkCruQ/zh-cn_image_0000002805988022.png) 
 
 | darkcyan  | #008b8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/x90elCM4TiuCDPVu9A-k0A/zh-cn_image_0000002834467713.png) 
 
 | darkgoldenrod  | #b8860b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/gOdni6iES2qeqTjO6H88YQ/zh-cn_image_0000002806147960.png) 
 
 | darkgray  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/c8gZDG1hTRe8bE289VnRHA/zh-cn_image_0000002834387715.png) 
 
 | darkgreen  | #006400  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/KVwAXfOcTtGVG7n0sL1MUg/zh-cn_image_0000002805988024.png) 
 
 | darkgrey  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/j_n43ehAQgGyhc5o4lIqtg/zh-cn_image_0000002834467715.png) 
 
 | darkkhaki  | #bdb76b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/I6GN_7akT4CqB2jPgO9R3w/zh-cn_image_0000002806147962.png) 
 
 | darkmagenta  | #8b008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/4w7PH4cTTYendB3iBrnfjQ/zh-cn_image_0000002834387717.png) 
 
 | darkolivegreen  | #556b2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/LxLzymFoRh6LCAuNVc1ddg/zh-cn_image_0000002805988026.png) 
 
 | darkorange  | #ff8c00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/UrU97QbMTXajGoGueiIicQ/zh-cn_image_0000002834467717.png) 
 
 | darkorchid  | #9932cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/ATUJOv54RteU3xZLIpFb6A/zh-cn_image_0000002806147964.png) 
 
 | darkred  | #8b0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/X5Ee1BSYTtSwOjrbj2fEAQ/zh-cn_image_0000002834387719.png) 
 
 | darksalmon  | #e9967a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/_blagVh7TZCFoHBzWABpEQ/zh-cn_image_0000002805988028.png) 
 
 | darkseagreen  | #8fbc8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/ohRuRq_eSsuNw4gioGiHhg/zh-cn_image_0000002834467719.png) 
 
 | darkslateblue  | #483d8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/Llt5S15QRTO7J7-Lf0bWNw/zh-cn_image_0000002806147966.png) 
 
 | darkslategray  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/V0aHIBebTKe2BzXjhVzdhQ/zh-cn_image_0000002834387721.png) 
 
 | darkslategrey  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/ZH-HCfapS0CBKxVNfJPRyQ/zh-cn_image_0000002805988030.png) 
 
 | darkturquoise  | #00ced1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/sLm0-JzFTiK1GgOspZJ1mw/zh-cn_image_0000002834467721.png) 
 
 | darkviolet  | #9400d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/CnrK9WfiTcmrC16ARpqi8w/zh-cn_image_0000002806147968.png) 
 
 | deeppink  | #ff1493  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/WfboYjAwT8ajdJ4fEEakoA/zh-cn_image_0000002834387723.png) 
 
 | deepskyblue  | #00bfff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/VObFBhSOTvKWDYC6WfWmXg/zh-cn_image_0000002805988032.png) 
 
 | dimgray  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/_NhvTDQURoOWLW3wObLq1w/zh-cn_image_0000002834467723.png) 
 
 | dimgrey  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/Ky90CIJaQ5e4yjusjHBeng/zh-cn_image_0000002806147970.png) 
 
 | dodgerblue  | #1e90ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/Ts8-aW5ITJegWfnS_cn9vg/zh-cn_image_0000002834387725.png) 
 
 | firebrick  | #b22222  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/3CkYSd-tQcern9yMuyBfSA/zh-cn_image_0000002805988034.png) 
 
 | floralwhite  | #fffaf0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/nsraOc--QiOlxoKHfVilcw/zh-cn_image_0000002834467725.png) 
 
 | forestgreen  | #228b22  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/inU-WRxvTXazAHU-LdogUQ/zh-cn_image_0000002806147972.png) 
 
 | fuchsia  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/nY3_foLWQp6IHkegf6Lcig/zh-cn_image_0000002834387727.png) 
 
 | gainsboro  | #dcdcdc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/24pBoL29T96fIHC8REj2WQ/zh-cn_image_0000002805988036.png) 
 
 | ghostwhite  | #f8f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/uqbaLun7Sg6pB9nlT10z8g/zh-cn_image_0000002834467727.png) 
 
 | gold  | #ffd700  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/2iLGaFX_RMiUk3lpOV4U7g/zh-cn_image_0000002806147974.png) 
 
 | goldenrod  | #daa520  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/HGJTCrnmQhqG85OEMUiabw/zh-cn_image_0000002834387729.png) 
 
 | gray  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/hukxlsumTTmIx9xhxYSzmQ/zh-cn_image_0000002805988038.png) 
 
 | green  | #008000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/7lZ_UBhZQJ-hL8-Y7C_j9w/zh-cn_image_0000002834467729.png) 
 
 | greenyellow  | #adff2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/9C98vgbGSHmk0c1iRx0DSQ/zh-cn_image_0000002806147976.png) 
 
 | grey  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/JaIVN-8yQauj1PseQE9XNw/zh-cn_image_0000002834387731.png) 
 
 | honeydew  | #f0fff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/F-uH6lHIS2OSkds-36YPJA/zh-cn_image_0000002805988040.png) 
 
 | hotpink  | #ff69b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/c96hhwScSgCUtvs3tGDBNw/zh-cn_image_0000002834467731.png) 
 
 | indianred  | #cd5c5c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/jQu4EMyYQjeCIyYIy0fn8w/zh-cn_image_0000002806147978.png) 
 
 | indigo  | #4b0082  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/66tgfkC2QminJFhoOEeWRA/zh-cn_image_0000002834387733.png) 
 
 | ivory  | #fffff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/mv8xKu3nRJ2ql28Nx9rfMA/zh-cn_image_0000002805988042.png) 
 
 | khaki  | #f0e68c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/h0FHyBtSSoyZo3fNdthpYQ/zh-cn_image_0000002834467733.png) 
 
 | lavender  | #e6e6fa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/X9rAQyfQSJi6NXxFwdGpqA/zh-cn_image_0000002806147980.png) 
 
 | lavenderblush  | #fff0f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/g01F63JSS62ABJMW_Ahb0Q/zh-cn_image_0000002834387735.png) 
 
 | lawngreen  | #7cfc00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/pEnzJQZFR5ii7_3Lx4aEiQ/zh-cn_image_0000002805988044.png) 
 
 | lemonchiffon  | #fffacd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/WQyysRi5Sb2_EDcylq8b9A/zh-cn_image_0000002834467735.png) 
 
 | lightblue  | #add8e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/O8VTm7ACTD2DS-38xR7mwA/zh-cn_image_0000002806147982.png) 
 
 | lightcoral  | #f08080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/XuiC7yZDQ3Gz9Uw_2WhzFw/zh-cn_image_0000002834387737.png) 
 
 | lightcyan  | #e0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/Ay3Jrq50SlundT9NfOWWyQ/zh-cn_image_0000002805988046.png) 
 
 | lightgoldenrodyellow  | #fafad2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/XylK17T8RiKoutusXT4X6Q/zh-cn_image_0000002834467737.png) 
 
 | lightgray  | #d3d3d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/04XWfLbuTZa3ZgdWI5QfvQ/zh-cn_image_0000002806147984.png) 
 
 | lightgreen  | #90ee90  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/DtZcg0CgTOiFdwrZqtqSoA/zh-cn_image_0000002834387739.png) 
 
 | lightpink  | #ffb6c1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/eYVAhaKtQxWGcU7E4FXL_w/zh-cn_image_0000002805988048.png) 
 
 | lightsalmon  | #ffa07a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/fxCBXpIqQM2THDQhCwgY_A/zh-cn_image_0000002834467739.png) 
 
 | lightseagreen  | #20b2aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/a9s9ZztoREKs8COhF3yG9g/zh-cn_image_0000002806147986.png) 
 
 | lightskyblue  | #87cefa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/vHR3ClmESMGb9KqjLTaclw/zh-cn_image_0000002834387741.png) 
 
 | lightslategray  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/hUG2pThcSyOrjCQbdxYkNw/zh-cn_image_0000002805988050.png) 
 
 | lightslategrey  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/1omJCcs9RL-2UcZ1dWaCAQ/zh-cn_image_0000002834467741.png) 
 
 | lightsteelblue  | #b0c4de  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/PKlRsbdDQoiAQh5LBXMyEw/zh-cn_image_0000002806147988.png) 
 
 | lightyellow  | #ffffe0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/u7c-ZOq9RLSc-ulG3aCUxg/zh-cn_image_0000002834387743.png) 
 
 | lime  | #00ff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/mmLflwNKSLiBIRjsAqnJHw/zh-cn_image_0000002805988052.png) 
 
 | limegreen  | #32cd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/VqwvmbUFRRaaPcU5ZXVdZQ/zh-cn_image_0000002834467743.png) 
 
 | linen  | #faf0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/90oyOGOERqmp0xNmvbPlkg/zh-cn_image_0000002806147990.png) 
 
 | magenta  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/OqAu-_eCR42WGcwLbj5iIw/zh-cn_image_0000002834387745.png) 
 
 | maroon  | #800000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/LEWUSFrDSj2mEjHpmX1v1g/zh-cn_image_0000002805988054.png) 
 
 | mediumaquamarine  | #66cdaa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/mBbknMf3SoS0p_rCpJqUZQ/zh-cn_image_0000002834467745.png) 
 
 | mediumblue  | #0000cd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/k7Y6Uu4DQSGCMv9p6TuA6g/zh-cn_image_0000002806147992.png) 
 
 | mediumorchid  | #ba55d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/PH7wGl-3TXmWs2xU9gN4fw/zh-cn_image_0000002834387747.png) 
 
 | mediumpurple  | #9370db  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/DA4hdwqzSbigBkr8qDku-g/zh-cn_image_0000002805988056.png) 
 
 | mediumseagreen  | #3cb371  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/xcccOPLAQTGLR5jj9UYrUA/zh-cn_image_0000002834467747.png) 
 
 | mediumslateblue  | #7b68ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/Y3lzj7hCRgKG3o0XSc9GhQ/zh-cn_image_0000002806147994.png) 
 
 | mediumspringgreen  | #00fa9a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/9YHqyX_NQreUHQ-PiPplkw/zh-cn_image_0000002834387749.png) 
 
 | mediumturquoise  | #48d1cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/dDBBf8AUTSub3ebY-g2WIw/zh-cn_image_0000002805988058.png) 
 
 | mediumvioletred  | #c71585  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/-rOdbx2xQG6JxoqZ4C43Zg/zh-cn_image_0000002834467749.png) 
 
 | midnightblue  | #191970  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/3FxTPzlkT_uoev_LiMtSJQ/zh-cn_image_0000002806147996.png) 
 
 | mintcream  | #f5fffa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/KtKk2G-FRqut8ZZntRgVMQ/zh-cn_image_0000002834387751.png) 
 
 | mistyrose  | #ffe4e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/QsfLlgPrTLSMCmqSUc91lg/zh-cn_image_0000002805988060.png) 
 
 | moccasin  | #ffe4b5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/ABQMJMAZRy6dmZcPu4dgmw/zh-cn_image_0000002834467751.png) 
 
 | navajowhite  | #ffdead  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/DrPNZA5LRXG1Mr5c1naOuQ/zh-cn_image_0000002806147998.png) 
 
 | navy  | #000080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/lppYjGxMSEO9yrcdF8nOwA/zh-cn_image_0000002834387753.png) 
 
 | oldlace  | #fdf5e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/3BMTKt2FTn-Xtt8_A7M_JQ/zh-cn_image_0000002805988062.png) 
 
 | olive  | #808000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/m3CVFvI6TIKhU7eoO37vOQ/zh-cn_image_0000002834467753.png) 
 
 | olivedrab  | #6b8e23  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/JnDSHqxGSVSRtmyiYDyEFw/zh-cn_image_0000002806148000.png) 
 
 | orange  | #ffa500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/Oy2WXziMSaWnwpLa0nMcgw/zh-cn_image_0000002834387755.png) 
 
 | orangered  | #ff4500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/zqNygTvyQa28wDfbn_cEmA/zh-cn_image_0000002805988064.png) 
 
 | orchid  | #da70d6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/wDvm4lBfQTWUQmuoiOb7Cw/zh-cn_image_0000002834467755.png) 
 
 | palegoldenrod  | #eee8aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/8pLFqPAnQeCGKltgxlGNRQ/zh-cn_image_0000002806148002.png) 
 
 | palegreen  | #98fb98  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/8ELyNLbuRtmMBP0iGRg4VQ/zh-cn_image_0000002834387757.png) 
 
 | paleturquoise  | #afeeee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/lBmc0tTgQg-peU3F_EBPMQ/zh-cn_image_0000002805988066.png) 
 
 | palevioletred  | #db7093  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/HVcRv-f_R56Vz2aoT4svEQ/zh-cn_image_0000002834467757.png) 
 
 | papayawhip  | #ffefd5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/4LOEtUbnQYSyBshK_2WMXA/zh-cn_image_0000002806148004.png) 
 
 | peachpuff  | #ffdab9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/mBY0WcsXSqi1aIJ2GCaapA/zh-cn_image_0000002834387759.png) 
 
 | peru  | #cd853f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/dwW0rOEqTP-acOPHSMtFVA/zh-cn_image_0000002805988068.png) 
 
 | pink  | #ffc0cb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/tGEAqfDzTBGVzK8zJ1TX6w/zh-cn_image_0000002834467759.png) 
 
 | plum  | #dda0dd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/gFkVJ9fhRHqRCHhf7t4Rtg/zh-cn_image_0000002806148006.png) 
 
 | powderblue  | #b0e0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/Z4NeANLfTEeh1Gnu7dyTIA/zh-cn_image_0000002834387761.png) 
 
 | purple  | #800080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/l5KwGb7eToCxO3cft1KcrQ/zh-cn_image_0000002805988070.png) 
 
 | rebeccapurple  | #663399  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/ntTEwQ07SQynH0u7PqgDyQ/zh-cn_image_0000002834467761.png) 
 
 | red  | #ff0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/jvlSKninRh6EK8y__s_pqA/zh-cn_image_0000002806148008.png) 
 
 | rosybrown  | #bc8f8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/pmd2Bmn-RNOsZg2JUeJZ-Q/zh-cn_image_0000002834387763.png) 
 
 | royalblue  | #4169e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/ygeoyreZTeaNWUE1w1p46g/zh-cn_image_0000002805988072.png) 
 
 | saddlebrown  | #8b4513  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/dOMfougDQ_aYHQLHgdrIcg/zh-cn_image_0000002834467763.png) 
 
 | salmon  | #fa8072  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/PLAgYOCZTIW859ER7muqxQ/zh-cn_image_0000002806148010.png) 
 
 | sandybrown  | #f4a460  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/wG4utxCwRhqTvhx0YLf-0g/zh-cn_image_0000002834387765.png) 
 
 | seagreen  | #2e8b57  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/Ta39BVx_T_Omwsjaxcw7GA/zh-cn_image_0000002805988074.png) 
 
 | seashell  | #fff5ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/CdwRW6-gTLKCJpmOnjKE1g/zh-cn_image_0000002834467765.png) 
 
 | sienna  | #a0522d  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/RWH3BEgdT86h077MqBZakQ/zh-cn_image_0000002806148012.png) 
 
 | silver  | #c0c0c0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/wrJbbkRsSsK3btO_ZBs3RQ/zh-cn_image_0000002834387767.png) 
 
 | skyblue  | #87ceeb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/keDtiKlqQUCLFVSXzqvr4Q/zh-cn_image_0000002805988076.png) 
 
 | slateblue  | #6a5acd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/lwaVI0VFQISZeAsr8KbALg/zh-cn_image_0000002834467767.png) 
 
 | slategray  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/5nbMDNbBTRy-nsJsOWs7lg/zh-cn_image_0000002806148014.png) 
 
 | slategrey  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/rlpRpWnlSaiiV-dq6pSgHA/zh-cn_image_0000002806148014.png) 
 
 | snow  | #fffafa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/nlOmTIjTRumZM43lpgl6lg/zh-cn_image_0000002834387769.png) 
 
 | springgreen  | #00ff7f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/4cg9yRp3T9COeVGrqxMW7Q/zh-cn_image_0000002805988078.png) 
 
 | steelblue  | #4682b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/deg_Y1geSJ-FJhq0VnqDEQ/zh-cn_image_0000002834467769.png) 
 
 | tan  | #d2b48c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/udos9ZWAT162vvUk1mbzQQ/zh-cn_image_0000002806148016.png) 
 
 | teal  | #008080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/YO1SiOPBSfSy1CXEdFvhUA/zh-cn_image_0000002834387771.png) 
 
 | thistle  | #d8bfd8  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/JwpVcwRqRbGnyIngD2gP9A/zh-cn_image_0000002805988080.png) 
 
 | tomato  | #ff6347  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/okyAi1FMTV2FoqfdNyDEeQ/zh-cn_image_0000002834467771.png) 
 
 | turquoise  | #40e0d0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/aeUVu7Y1Sz60FnsjGSL1HQ/zh-cn_image_0000002806148018.png) 
 
 | violet  | #ee82ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/dhT_t7HTQF-qWmFJsMzKAw/zh-cn_image_0000002834387773.png) 
 
 | wheat  | #f5deb3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/0O0Tc3HrRVWxsn6Ul4iE-Q/zh-cn_image_0000002805988082.png) 
 
 | white  | #ffffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/EIWSvPp3Q2W99JuHQn1uNg/zh-cn_image_0000002834467773.png) 
 
 | whitesmoke  | #f5f5f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/keTEPeDaRmOafCnYEA9QyA/zh-cn_image_0000002806148020.png) 
 
 | yellow  | #ffff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/buAgXY5iR3uO-wWPV59ElA/zh-cn_image_0000002834387775.png) 
 
 | yellowgreen  | #9acd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/hOQtrXxiQQWB-8rc2aB-vg/zh-cn_image_0000002805988084.png)
