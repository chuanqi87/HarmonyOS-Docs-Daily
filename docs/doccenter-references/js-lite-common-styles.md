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
  
  
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/5GIIN7m4S6ebwYlO2dtK3Q/note_3.0-zh-cn.png) 
 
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
  
 | aliceblue  | #f0f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/f6tbKyD2QIqU_OcUOR4L9Q/zh-cn_image_0000002793039610.png) 
 
 | antiquewhite  | #faebd7  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/-XMXW2rJQ8uDbpsKh5dmTA/zh-cn_image_0000002792879640.png) 
 
 | aqua  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/atGu_eT5SWGtd6WE5kiBbQ/zh-cn_image_0000002821839543.png) 
 
 | aquamarine  | #7fffd4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/-_ioB4p3Suew8icvIbOqBg/zh-cn_image_0000002821759545.png) 
 
 | azure  | #f0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/zL3e2npMSfGYgMchK9snRw/zh-cn_image_0000002793039612.png) 
 
 | beige  | #f5f5dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/gYmT5PltTO-ke0TCW-qhBw/zh-cn_image_0000002792879642.png) 
 
 | bisque  | #ffe4c4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/Xbi8uw5sRgKCvLWodtm88Q/zh-cn_image_0000002821839545.png) 
 
 | black  | #000000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/iIcmDkMISDmajJw28EilLg/zh-cn_image_0000002821759547.png) 
 
 | blanchedalmond  | #ffebcd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/enpeUy1LRxeOnqrxNkNEng/zh-cn_image_0000002793039614.png) 
 
 | blue  | #0000ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/3d4fjIONSGmDzIyAOkQQ3w/zh-cn_image_0000002792879644.png) 
 
 | blueviolet  | #8a2be2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/US5cpqYZSS-WX9y9LdOiew/zh-cn_image_0000002821839547.png) 
 
 | brown  | #a52a2a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/KTSxE1UbR6i3wNa4DUaMTQ/zh-cn_image_0000002821759549.png) 
 
 | burlywood  | #deB887  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/FvIKgs4RTX2-snK3hwdxVA/zh-cn_image_0000002793039616.png) 
 
 | cadetblue  | #5f9ea0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/mQ_AgWXPTIWCtMBqeqtPEA/zh-cn_image_0000002792879646.png) 
 
 | chartreuse  | #7fff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/ZuXdiXbPQI-ggZc1TYPpjw/zh-cn_image_0000002821839549.png) 
 
 | chocolate  | #d2691e  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/EzfCGDZTRGmZM9_TU49IJg/zh-cn_image_0000002821759551.png) 
 
 | coral  | #ff7f50  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/gG6-In1lThqQqm5dT6XA1g/zh-cn_image_0000002793039618.png) 
 
 | cornflowerblue  | #6495ed  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/ztntMtYFT6OoR3qS5ap3PA/zh-cn_image_0000002792879648.png) 
 
 | cornsilk  | #fff8dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/ZF-p-iNYScSIZKCaH-zfHA/zh-cn_image_0000002821839551.png) 
 
 | crimson  | #dc143c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/WqmtBIOXQ_q8vpE0TMCNXA/zh-cn_image_0000002821759553.png) 
 
 | cyan  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/q_1nSla1QyywEr0G3V116g/zh-cn_image_0000002793039620.png) 
 
 | darkblue  | #00008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/qO-OyvAdTGKs0Nt3jQRAfQ/zh-cn_image_0000002792879650.png) 
 
 | darkcyan  | #008b8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/j6nhqPgqREmmcyL8RAj6ZA/zh-cn_image_0000002821839555.png) 
 
 | darkgoldenrod  | #b8860b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/dBJXwq9xTXWthO-ZyYQgJA/zh-cn_image_0000002821759555.png) 
 
 | darkgray  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/mTF5ghDmRvKbWRbIT7zOiw/zh-cn_image_0000002793039622.png) 
 
 | darkgreen  | #006400  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/3c-5aub-SNOmy1EUc_PWDw/zh-cn_image_0000002792879652.png) 
 
 | darkgrey  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/zjSALIrZT_CeKcR0Luwi2w/zh-cn_image_0000002821839557.png) 
 
 | darkkhaki  | #bdb76b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/MMtEgcUyQaiQaGQ_VDzXrA/zh-cn_image_0000002821759557.png) 
 
 | darkmagenta  | #8b008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/162Pl-0gTOOI37x4tJzirQ/zh-cn_image_0000002793039624.png) 
 
 | darkolivegreen  | #556b2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/bOPhzy1DSNOJ1OdBbxRb7A/zh-cn_image_0000002792879654.png) 
 
 | darkorange  | #ff8c00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/XCZZz90kStym2I5jn06Q8g/zh-cn_image_0000002821839559.png) 
 
 | darkorchid  | #9932cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/SqJ4nCyiRziKzSS_3cBCNg/zh-cn_image_0000002821759559.png) 
 
 | darkred  | #8b0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/B1b0z5u4Q6KEXVepV2eX4Q/zh-cn_image_0000002793039626.png) 
 
 | darksalmon  | #e9967a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/BhxljNP4TA2RM3ChHURNoQ/zh-cn_image_0000002792879656.png) 
 
 | darkseagreen  | #8fbc8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/-7sZBx4lRSebMUuv2Iog6w/zh-cn_image_0000002821839561.png) 
 
 | darkslateblue  | #483d8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/DfA6GcIzSWqfwU2CnkoF5g/zh-cn_image_0000002821759561.png) 
 
 | darkslategray  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/y89Nr28STcqUxnEgp2Hjqg/zh-cn_image_0000002793039628.png) 
 
 | darkslategrey  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/ABF3wakTSIGShbw1gnnPvw/zh-cn_image_0000002792879658.png) 
 
 | darkturquoise  | #00ced1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/TY1KH5ReQy6URr8MQ1ev7g/zh-cn_image_0000002821839563.png) 
 
 | darkviolet  | #9400d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/zo4ljHrFRnOFFU-O5sGSaQ/zh-cn_image_0000002821759563.png) 
 
 | deeppink  | #ff1493  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/-vJ0rWMyTwGE5fw-C7Fdig/zh-cn_image_0000002793039630.png) 
 
 | deepskyblue  | #00bfff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/mU0q1q3fSlqnWXz1Cz_cdA/zh-cn_image_0000002792879660.png) 
 
 | dimgray  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/0D_YV-fWSg2EKaFpphxkgQ/zh-cn_image_0000002821839565.png) 
 
 | dimgrey  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/3M6LpOe1Q6GuVkCqfGDsmg/zh-cn_image_0000002821759565.png) 
 
 | dodgerblue  | #1e90ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/YYq-8CSAT2GmfTj15LifUQ/zh-cn_image_0000002793039632.png) 
 
 | firebrick  | #b22222  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/yFoAkVD2RxOGoNLeT2yhmw/zh-cn_image_0000002792879662.png) 
 
 | floralwhite  | #fffaf0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/nxICaiOzQRGGp68-P_yiUw/zh-cn_image_0000002821839567.png) 
 
 | forestgreen  | #228b22  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/ifFZtUsBRyWZpbFe3EjkBg/zh-cn_image_0000002821759567.png) 
 
 | fuchsia  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/z29Wwt_FQbCG_1KZ0rlArA/zh-cn_image_0000002793039634.png) 
 
 | gainsboro  | #dcdcdc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/x0kwoG47SIKmKke7wGbyyQ/zh-cn_image_0000002792879664.png) 
 
 | ghostwhite  | #f8f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/__sqPh7RTkmaAuGuGRWkKw/zh-cn_image_0000002821839569.png) 
 
 | gold  | #ffd700  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/YTVSHC6VSjiDCTFCwQFy3w/zh-cn_image_0000002821759569.png) 
 
 | goldenrod  | #daa520  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/OpcSUrwkRrSlm_8mPOS8bg/zh-cn_image_0000002793039636.png) 
 
 | gray  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/EXUH2Fr_SIKwSqYYJ1K9Og/zh-cn_image_0000002792879666.png) 
 
 | green  | #008000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/k71ulSEPSz-XtZk045zBlA/zh-cn_image_0000002821839571.png) 
 
 | greenyellow  | #adff2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/uV1IDMdvSEeEUOH-tAM9Ew/zh-cn_image_0000002821759571.png) 
 
 | grey  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/LhdcWRt3R7eSrcMQOa_AOg/zh-cn_image_0000002793039638.png) 
 
 | honeydew  | #f0fff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/7DOijI2fQCavzRJpNg8C_Q/zh-cn_image_0000002792879668.png) 
 
 | hotpink  | #ff69b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/ca2Eut6zQXqmhuWs7XUWmw/zh-cn_image_0000002821839573.png) 
 
 | indianred  | #cd5c5c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/995xo0LvQXyNeB6lNhpIfA/zh-cn_image_0000002821759573.png) 
 
 | indigo  | #4b0082  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/jjhsi9_VRUOPWyu-rC-VpA/zh-cn_image_0000002793039640.png) 
 
 | ivory  | #fffff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/MskeQicoQYOSCtPTB1AoMg/zh-cn_image_0000002792879670.png) 
 
 | khaki  | #f0e68c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/D_vFKAYuQ1W_f4FbH5Nq8Q/zh-cn_image_0000002821839575.png) 
 
 | lavender  | #e6e6fa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/Q2dSwPgXQB-ZxsMaDXSYrA/zh-cn_image_0000002821759575.png) 
 
 | lavenderblush  | #fff0f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/qusMO8OCRW6MMaPMPVRi2A/zh-cn_image_0000002793039642.png) 
 
 | lawngreen  | #7cfc00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/gp81N2e6SK267NoeG_t-Xg/zh-cn_image_0000002792879672.png) 
 
 | lemonchiffon  | #fffacd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/Wwm2xXK7T1-CerMy0HwCJg/zh-cn_image_0000002821839577.png) 
 
 | lightblue  | #add8e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/lECZ_CMZQRexTxT7H6rd6Q/zh-cn_image_0000002821759577.png) 
 
 | lightcoral  | #f08080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/3TjURWXdTFCkAbAtBBeDMA/zh-cn_image_0000002793039644.png) 
 
 | lightcyan  | #e0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/eQYM9SzbT0CZ9CDCACYv2w/zh-cn_image_0000002792879674.png) 
 
 | lightgoldenrodyellow  | #fafad2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/hkecn-PSR727eVtdjw5f5Q/zh-cn_image_0000002821839579.png) 
 
 | lightgray  | #d3d3d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/ryKsPIAnSwe2OV_9dGynIg/zh-cn_image_0000002821759579.png) 
 
 | lightgreen  | #90ee90  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/BckGlD3DRgat5frQlymr2w/zh-cn_image_0000002793039646.png) 
 
 | lightpink  | #ffb6c1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/fvP0XK84T72jKYsNojKsQQ/zh-cn_image_0000002792879676.png) 
 
 | lightsalmon  | #ffa07a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/3JujQSyzTwOdQrugQfAllA/zh-cn_image_0000002821839581.png) 
 
 | lightseagreen  | #20b2aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/yhKH-KoVRienuEQGsZb6_g/zh-cn_image_0000002821759581.png) 
 
 | lightskyblue  | #87cefa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/XE1sq4ewRb-Y8SNlC3O5lg/zh-cn_image_0000002793039648.png) 
 
 | lightslategray  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/XsUTN7KxQ1-J_RRQ-j90vQ/zh-cn_image_0000002792879678.png) 
 
 | lightslategrey  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/ShD3QLgzQtOrfQfkYwsQqg/zh-cn_image_0000002821839583.png) 
 
 | lightsteelblue  | #b0c4de  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/oXhh2o8XSgOYO0UYdid8aQ/zh-cn_image_0000002821759583.png) 
 
 | lightyellow  | #ffffe0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/_bLbN8xjRsmuhdXmtVDizg/zh-cn_image_0000002793039650.png) 
 
 | lime  | #00ff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/-LqyNGuzSVeU9-8vW_j21g/zh-cn_image_0000002792879680.png) 
 
 | limegreen  | #32cd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/iGkOCYEmQ7uTWtV8o0iC0g/zh-cn_image_0000002821839585.png) 
 
 | linen  | #faf0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/ft2mIH-kS6Wtq0HuX19bzQ/zh-cn_image_0000002821759587.png) 
 
 | magenta  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/nr3tZx9vSFGL_Mf_7dYpog/zh-cn_image_0000002793039652.png) 
 
 | maroon  | #800000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/wGhg-GJrS0eP4oNPqpm-Ig/zh-cn_image_0000002792879682.png) 
 
 | mediumaquamarine  | #66cdaa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/UGM3WLhrSLms6WUkrJq9wA/zh-cn_image_0000002821839587.png) 
 
 | mediumblue  | #0000cd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/EpfHEFzcRWCi_BhntJBEeQ/zh-cn_image_0000002821759589.png) 
 
 | mediumorchid  | #ba55d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/3a5C6BYjS3yyn57_nILRXg/zh-cn_image_0000002793039654.png) 
 
 | mediumpurple  | #9370db  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/5jk-Di8cRxqFJURuiRtR8w/zh-cn_image_0000002792879684.png) 
 
 | mediumseagreen  | #3cb371  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/u4aQvPsCTkGRd3yT3LDKGQ/zh-cn_image_0000002821839589.png) 
 
 | mediumslateblue  | #7b68ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/YsBCna6FSTCUXJua3qpRow/zh-cn_image_0000002821759591.png) 
 
 | mediumspringgreen  | #00fa9a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/idJiIndETiGEsBFXl1ItXA/zh-cn_image_0000002793039656.png) 
 
 | mediumturquoise  | #48d1cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/ZtPYMmmZTpeYEunoxQUcaA/zh-cn_image_0000002792879686.png) 
 
 | mediumvioletred  | #c71585  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/rV0LCrERQjyplxEmWGUS9g/zh-cn_image_0000002821839591.png) 
 
 | midnightblue  | #191970  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/sWDhPYjOSfiXqm2ZwsAQAg/zh-cn_image_0000002821759593.png) 
 
 | mintcream  | #f5fffa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/HYkzO0EHR4awa6QHDvm1Mg/zh-cn_image_0000002793039658.png) 
 
 | mistyrose  | #ffe4e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/TApd0SMeTGqbxNZHqrpIgA/zh-cn_image_0000002792879688.png) 
 
 | moccasin  | #ffe4b5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/PWxrO_dPQtKnw-URnax8UQ/zh-cn_image_0000002821839593.png) 
 
 | navajowhite  | #ffdead  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/E5HK_U5kTOWEakxyyD7XDQ/zh-cn_image_0000002821759595.png) 
 
 | navy  | #000080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/ZDfmWSnFRh6NwH_4X4P1NA/zh-cn_image_0000002793039660.png) 
 
 | oldlace  | #fdf5e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/xP1BashhR4aY8MkvfUP-Hw/zh-cn_image_0000002792879690.png) 
 
 | olive  | #808000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/z97diIe4ScqN0eYpg-NQEw/zh-cn_image_0000002821839595.png) 
 
 | olivedrab  | #6b8e23  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/30N_cZXJS-Cp5i8GPGJQSg/zh-cn_image_0000002821759597.png) 
 
 | orange  | #ffa500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/UIsgx7XgQHSXjPDgscdbgA/zh-cn_image_0000002793039662.png) 
 
 | orangered  | #ff4500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/TcD-Y2mUTvalaZR1OQvf6w/zh-cn_image_0000002792879692.png) 
 
 | orchid  | #da70d6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/b_fZypgqTB6SyIh3K23huw/zh-cn_image_0000002821839597.png) 
 
 | palegoldenrod  | #eee8aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/I5eIrLT7SG6rQFaEiOnhqQ/zh-cn_image_0000002821759599.png) 
 
 | palegreen  | #98fb98  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/LIqetl6cQ3G78EWDFH-9Pg/zh-cn_image_0000002793039664.png) 
 
 | paleturquoise  | #afeeee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/Gmvv2n62QH23tYlaByMvng/zh-cn_image_0000002792879694.png) 
 
 | palevioletred  | #db7093  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/3D3r2zcnSKagwVB1dJv_IA/zh-cn_image_0000002821839599.png) 
 
 | papayawhip  | #ffefd5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/fAKmWp1qTwaqF0Er30Harg/zh-cn_image_0000002821759601.png) 
 
 | peachpuff  | #ffdab9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/t621cnelR5O2haZi6HQLLA/zh-cn_image_0000002793039666.png) 
 
 | peru  | #cd853f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/EN23xy1HQwu5i9bkDejTcg/zh-cn_image_0000002792879696.png) 
 
 | pink  | #ffc0cb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/w9TvU56CQIuMnof29kIxUQ/zh-cn_image_0000002821839601.png) 
 
 | plum  | #dda0dd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/f9DWFDqpRheoMo66-KYfBw/zh-cn_image_0000002821759603.png) 
 
 | powderblue  | #b0e0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/j1xvHPbmSMmIySezM0FB6A/zh-cn_image_0000002793039668.png) 
 
 | purple  | #800080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/OneACEFZQs-3x-nR_84uLA/zh-cn_image_0000002792879698.png) 
 
 | rebeccapurple  | #663399  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/r-L_CaUNQk29cvaKKBeMjg/zh-cn_image_0000002821839603.png) 
 
 | red  | #ff0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/u9EPaaRRRi-CpIc32nUMAQ/zh-cn_image_0000002821759605.png) 
 
 | rosybrown  | #bc8f8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/iP-7jQV4S5e5xfdDTFdlyg/zh-cn_image_0000002793039670.png) 
 
 | royalblue  | #4169e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/b8v5t5mKRrCSOR7bULpGAA/zh-cn_image_0000002792879700.png) 
 
 | saddlebrown  | #8b4513  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/33uzZagWR6-zoC5tAUuWKQ/zh-cn_image_0000002821839605.png) 
 
 | salmon  | #fa8072  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/k6nha83tTcKnS_Ag4hRf2A/zh-cn_image_0000002821759607.png) 
 
 | sandybrown  | #f4a460  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/UTPKn-QjSWGoE2ju_gxJrg/zh-cn_image_0000002793039672.png) 
 
 | seagreen  | #2e8b57  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/Dnnhsd3QQk-5XSJOGooA6A/zh-cn_image_0000002792879702.png) 
 
 | seashell  | #fff5ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/AnGYKLm8SjC8Y1zfchXorw/zh-cn_image_0000002821839607.png) 
 
 | sienna  | #a0522d  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/CGjSzM2XQ5eAhIqGhzmQIQ/zh-cn_image_0000002821759609.png) 
 
 | silver  | #c0c0c0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/V-n5xPTCRy-8t0akYOyPXQ/zh-cn_image_0000002793039674.png) 
 
 | skyblue  | #87ceeb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/0b7PC-q0R7W-4klyODmuiA/zh-cn_image_0000002792879704.png) 
 
 | slateblue  | #6a5acd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/Dm60pom-Q8y9U6ZWr1Ta7w/zh-cn_image_0000002821839609.png) 
 
 | slategray  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/TRTGk59BTLC9aycIfdTdvw/zh-cn_image_0000002821759611.png) 
 
 | slategrey  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/01qwoKghTUS8iakb7_um4g/zh-cn_image_0000002821759611.png) 
 
 | snow  | #fffafa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/A8WfzmoOQRm75n4C2RGj0Q/zh-cn_image_0000002793039676.png) 
 
 | springgreen  | #00ff7f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/5BpHiAumT9-CCK3n33kxHw/zh-cn_image_0000002792879706.png) 
 
 | steelblue  | #4682b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/-OZHv_V8RtmJ-jvUlfsrWQ/zh-cn_image_0000002821839611.png) 
 
 | tan  | #d2b48c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/IWt1VKksQiKz-uLiaENiPw/zh-cn_image_0000002821759613.png) 
 
 | teal  | #008080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/UuT6IBd8Seat2LQ41xP67Q/zh-cn_image_0000002793039678.png) 
 
 | thistle  | #d8bfd8  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/mJRS7ky4TQeFKBArd_4fnA/zh-cn_image_0000002792879708.png) 
 
 | tomato  | #ff6347  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/FFZv-eGbSHSnMXCcl-NjfQ/zh-cn_image_0000002821839613.png) 
 
 | turquoise  | #40e0d0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/6_JW84tVTtKYZ5aPAoUdFQ/zh-cn_image_0000002821759615.png) 
 
 | violet  | #ee82ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/EIB3-TAhS2mMhOV39orhtw/zh-cn_image_0000002793039680.png) 
 
 | wheat  | #f5deb3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/bSd1ktlhTbeBORoTMQHEVA/zh-cn_image_0000002792879710.png) 
 
 | white  | #ffffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/5y7sl7nNSsSEBdNE3dAWrg/zh-cn_image_0000002821839615.png) 
 
 | whitesmoke  | #f5f5f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/7opAM6S4RT2q9ryAos5Y7g/zh-cn_image_0000002821759617.png) 
 
 | yellow  | #ffff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/NKBoldubSTS7QO237tkYaQ/zh-cn_image_0000002793039682.png) 
 
 | yellowgreen  | #9acd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/2tYoOIJ1QJ2-d11MHKC13w/zh-cn_image_0000002792879712.png)
