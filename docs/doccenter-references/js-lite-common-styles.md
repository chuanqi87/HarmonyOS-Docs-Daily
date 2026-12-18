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
  
  
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/HO5doefmT52S08eqJDDUUg/note_3.0-zh-cn.png) 
 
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
  
 | aliceblue  | #f0f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/AgmsKmOYRyCiDDdGtPrAAQ/zh-cn_image_0000002810366474.png) 
 
 | antiquewhite  | #faebd7  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/Iy2iUmxCTVu2LSDjKNtRBA/zh-cn_image_0000002838526373.png) 
 
 | aqua  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/-eqjUf22SuesGXd-yggeSg/zh-cn_image_0000002810526470.png) 
 
 | aquamarine  | #7fffd4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/UL195Z7gTgeY9HNVtuTIcw/zh-cn_image_0000002838486403.png) 
 
 | azure  | #f0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/ddLW4n8wQm6Z2MmOGeJDhw/zh-cn_image_0000002810366476.png) 
 
 | beige  | #f5f5dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/Dd2oV-LnTkmLNjrI3UKZ_A/zh-cn_image_0000002838526375.png) 
 
 | bisque  | #ffe4c4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/WDJnNOc9SmGhUXbtZ02wvg/zh-cn_image_0000002810526472.png) 
 
 | black  | #000000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/-zuvvPGlSSSMRdCyrVT04Q/zh-cn_image_0000002838486405.png) 
 
 | blanchedalmond  | #ffebcd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/F2OLRpNWRdSVJ1IQuBQ0IA/zh-cn_image_0000002810366478.png) 
 
 | blue  | #0000ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/h74DWjirTByRob-GPANhtA/zh-cn_image_0000002838526377.png) 
 
 | blueviolet  | #8a2be2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/0XHgqnOSTQ20dRblLBvXRQ/zh-cn_image_0000002810526474.png) 
 
 | brown  | #a52a2a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/J8HMJNxhTOGbMd-G72otbQ/zh-cn_image_0000002838486407.png) 
 
 | burlywood  | #deB887  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/65YbvwQjRq20pXjJhLCBMA/zh-cn_image_0000002810366480.png) 
 
 | cadetblue  | #5f9ea0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/H1MTcZP9TFWphl6UX-FkiQ/zh-cn_image_0000002838526379.png) 
 
 | chartreuse  | #7fff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/A8nzM9ZuR5m2MUg_4BLzsA/zh-cn_image_0000002810526476.png) 
 
 | chocolate  | #d2691e  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/JNw69qjkTmWN0lrsOvUbaA/zh-cn_image_0000002838486409.png) 
 
 | coral  | #ff7f50  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/aDFscg3cRIazYgYXcN6_Yg/zh-cn_image_0000002810366482.png) 
 
 | cornflowerblue  | #6495ed  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/_cgYDBU4Q3q7lJhVNyBV-w/zh-cn_image_0000002838526381.png) 
 
 | cornsilk  | #fff8dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/ODZwmn4mTb2eJzpxw7JPCg/zh-cn_image_0000002810526478.png) 
 
 | crimson  | #dc143c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/fqzgCj1SSTWsYkobENHUQA/zh-cn_image_0000002838486411.png) 
 
 | cyan  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/15HpMMyBRcWKhKGCvWdbBg/zh-cn_image_0000002810366484.png) 
 
 | darkblue  | #00008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/0NxOrTceSXuNkqUVoFawpQ/zh-cn_image_0000002838526383.png) 
 
 | darkcyan  | #008b8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/pNpFZIT7Q_OqAr1yaqRmYA/zh-cn_image_0000002810526480.png) 
 
 | darkgoldenrod  | #b8860b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/yCwli1keSzS10vxMOL5uMA/zh-cn_image_0000002838486413.png) 
 
 | darkgray  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/o0dViYy8QiiDkH5MKk5RHA/zh-cn_image_0000002810366486.png) 
 
 | darkgreen  | #006400  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/dgehBHfnRryW56A_KSKL7Q/zh-cn_image_0000002838526385.png) 
 
 | darkgrey  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/VoBZys-pSom0xifP17knjg/zh-cn_image_0000002810526482.png) 
 
 | darkkhaki  | #bdb76b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/Aj3olhRkQKKIcikJXw19Jg/zh-cn_image_0000002838486415.png) 
 
 | darkmagenta  | #8b008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/kkJdLSAlTLKNhF-B64UAPQ/zh-cn_image_0000002810366488.png) 
 
 | darkolivegreen  | #556b2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/WZjZpOwVRx6J0dL05CFhJg/zh-cn_image_0000002838526387.png) 
 
 | darkorange  | #ff8c00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/kUVw9425QEmuOFvY2VoIyg/zh-cn_image_0000002810526484.png) 
 
 | darkorchid  | #9932cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/uOdA8xahS3ms8R0KehhgJw/zh-cn_image_0000002838486417.png) 
 
 | darkred  | #8b0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/P2ieFEx3RKq7NGGZqk8vnQ/zh-cn_image_0000002810366490.png) 
 
 | darksalmon  | #e9967a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/kvAETaWNR928lZB50w22Vw/zh-cn_image_0000002838526389.png) 
 
 | darkseagreen  | #8fbc8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/ZMmbn5vLQB2bUTA7bIy_hA/zh-cn_image_0000002810526486.png) 
 
 | darkslateblue  | #483d8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/9HhM2jNdSCyFI7qdY7OrSw/zh-cn_image_0000002838486419.png) 
 
 | darkslategray  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/djDHcywJSg-Bj2D9Po08Tg/zh-cn_image_0000002810366492.png) 
 
 | darkslategrey  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/msvV8rxkRWKDid3jNyV3kw/zh-cn_image_0000002838526391.png) 
 
 | darkturquoise  | #00ced1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/ECaLYv_eQyysr6bYNu5r7A/zh-cn_image_0000002810526488.png) 
 
 | darkviolet  | #9400d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/NKIfcH0UTzKo-fDHtlQLMg/zh-cn_image_0000002838486421.png) 
 
 | deeppink  | #ff1493  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/BLBtenTtQpawz2WnKIp7mw/zh-cn_image_0000002810366494.png) 
 
 | deepskyblue  | #00bfff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/NHQj1_9BSCOoUIztGERTIg/zh-cn_image_0000002838526393.png) 
 
 | dimgray  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/zZ-oZfmEQfmK48OtFXRhNQ/zh-cn_image_0000002810526490.png) 
 
 | dimgrey  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/0mMLvJQ2TlCqeKWNku4Pmw/zh-cn_image_0000002838486423.png) 
 
 | dodgerblue  | #1e90ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/lJps_2jqR8aC5OZHtB6r3g/zh-cn_image_0000002810366496.png) 
 
 | firebrick  | #b22222  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/zECQxEb4RtmRdfuPqsyTBA/zh-cn_image_0000002838526395.png) 
 
 | floralwhite  | #fffaf0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/tXAPLQW-TeG2IX5cmDs9GA/zh-cn_image_0000002810526492.png) 
 
 | forestgreen  | #228b22  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/UAfVhUvnTFWACbhT2fCYCw/zh-cn_image_0000002838486425.png) 
 
 | fuchsia  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/7yWx_cr4SeCRkVbcprv-Kw/zh-cn_image_0000002810366498.png) 
 
 | gainsboro  | #dcdcdc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/o9ijwH9ZTn6U1NhKlqxgmw/zh-cn_image_0000002838526397.png) 
 
 | ghostwhite  | #f8f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/kKalMwIpR-uZaCxm9tJuSg/zh-cn_image_0000002810526494.png) 
 
 | gold  | #ffd700  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/XZJ8yZlIRBuOzC45ZSfEHA/zh-cn_image_0000002838486427.png) 
 
 | goldenrod  | #daa520  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/Tz4Qwm__QCeTN5vpSaX6JA/zh-cn_image_0000002810366500.png) 
 
 | gray  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/MS2F4np8QpyCALWtF5DFKw/zh-cn_image_0000002838526399.png) 
 
 | green  | #008000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/9SG6PjDOR2yTz7q1W4g00Q/zh-cn_image_0000002810526496.png) 
 
 | greenyellow  | #adff2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/49YqqOSPSIOhsborR9Q3Vg/zh-cn_image_0000002838486429.png) 
 
 | grey  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/7w93Nx47RjiV6f6oezxSNA/zh-cn_image_0000002810366502.png) 
 
 | honeydew  | #f0fff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/IbgAIzfUQ-q5XJGcNGzXVQ/zh-cn_image_0000002838526401.png) 
 
 | hotpink  | #ff69b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/tayVxzU8QQyN3XKZ3IvRNQ/zh-cn_image_0000002810526498.png) 
 
 | indianred  | #cd5c5c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/yxHoNSEcQ5uqIC0keTXKdA/zh-cn_image_0000002838486431.png) 
 
 | indigo  | #4b0082  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/4MxcwgWYSjqBiPv4zQVM9g/zh-cn_image_0000002810366504.png) 
 
 | ivory  | #fffff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/5fyGjA9oT_6Iq7XipK6UzQ/zh-cn_image_0000002838526403.png) 
 
 | khaki  | #f0e68c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/K5nbEHCFTZqSaP2SrdSugw/zh-cn_image_0000002810526500.png) 
 
 | lavender  | #e6e6fa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/TIyLC5XhR8Om4CLd7rwXwA/zh-cn_image_0000002838486433.png) 
 
 | lavenderblush  | #fff0f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/yD8lfrNjSca1ICNDgaEjwQ/zh-cn_image_0000002810366506.png) 
 
 | lawngreen  | #7cfc00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/rKaeoNhgTrCgglAq26I4pw/zh-cn_image_0000002838526405.png) 
 
 | lemonchiffon  | #fffacd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/LHhZF8mxRKGyEalpY8cj5w/zh-cn_image_0000002810526502.png) 
 
 | lightblue  | #add8e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/LaMTDNtcQlia4xwne7WgWA/zh-cn_image_0000002838486435.png) 
 
 | lightcoral  | #f08080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/X4h66tLATDyP1U19vxIEIA/zh-cn_image_0000002810366508.png) 
 
 | lightcyan  | #e0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/vqoTvvoOQRui3oH2Cb0Thg/zh-cn_image_0000002838526407.png) 
 
 | lightgoldenrodyellow  | #fafad2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/jldqJk0WS7Kb6DpH6YWeJw/zh-cn_image_0000002810526504.png) 
 
 | lightgray  | #d3d3d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/fy0xewflRHyhhgZsdSPy_w/zh-cn_image_0000002838486437.png) 
 
 | lightgreen  | #90ee90  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/MYud0kvyRS6m1PpCPVd7og/zh-cn_image_0000002810366510.png) 
 
 | lightpink  | #ffb6c1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/PyHzZPcfR4WoHu8azaBYlA/zh-cn_image_0000002838526409.png) 
 
 | lightsalmon  | #ffa07a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/VYE3PNZ3RJ2cpEXyoVEZbA/zh-cn_image_0000002810526506.png) 
 
 | lightseagreen  | #20b2aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/lmvM9i6kTImVGz6i8PTcGg/zh-cn_image_0000002838486439.png) 
 
 | lightskyblue  | #87cefa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/hkoeGmk1R7C9ry_bySMD4Q/zh-cn_image_0000002810366512.png) 
 
 | lightslategray  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/Ae4-yxGATHGpJU-ext0CXg/zh-cn_image_0000002838526411.png) 
 
 | lightslategrey  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/MzlaT8MSQvWaBO6Q30T5KQ/zh-cn_image_0000002810526508.png) 
 
 | lightsteelblue  | #b0c4de  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/gB96BIeMQim-elhneh80ug/zh-cn_image_0000002838486441.png) 
 
 | lightyellow  | #ffffe0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/2y9dAP6lTKaDU9vluwF_xQ/zh-cn_image_0000002810366514.png) 
 
 | lime  | #00ff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/wMZgLp8TR420303rzNT1VA/zh-cn_image_0000002838526413.png) 
 
 | limegreen  | #32cd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/OCCwecO2SNOyfJjfaCw5Ww/zh-cn_image_0000002810526510.png) 
 
 | linen  | #faf0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/8o8r3zGMT3-LVhC4csX_vA/zh-cn_image_0000002838486443.png) 
 
 | magenta  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/U3PrX6pRSwar_tgQJGP8DA/zh-cn_image_0000002810366516.png) 
 
 | maroon  | #800000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/EgYgoECYTla7cmL9EA-qjQ/zh-cn_image_0000002838526415.png) 
 
 | mediumaquamarine  | #66cdaa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/5rnRMbOxRqSwvDPD3SoLRw/zh-cn_image_0000002810526512.png) 
 
 | mediumblue  | #0000cd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/vafm3jknSseQdxuNKq53Tg/zh-cn_image_0000002838486445.png) 
 
 | mediumorchid  | #ba55d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/AdOxDxkbTVmQp-4ZEdYP6Q/zh-cn_image_0000002810366518.png) 
 
 | mediumpurple  | #9370db  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/jgG_ZEZ4R7etZr5ovEN55A/zh-cn_image_0000002838526417.png) 
 
 | mediumseagreen  | #3cb371  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/xLAQaDZlRhOA9XKeMtZTHA/zh-cn_image_0000002810526514.png) 
 
 | mediumslateblue  | #7b68ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/ylCotgyLS6yoFXug1uSmdg/zh-cn_image_0000002838486447.png) 
 
 | mediumspringgreen  | #00fa9a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/UMXMYa3PQJ2Ahk_q1m-3jg/zh-cn_image_0000002810366520.png) 
 
 | mediumturquoise  | #48d1cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/FvcoS4vdTFKwa2VnKE54Sg/zh-cn_image_0000002838526419.png) 
 
 | mediumvioletred  | #c71585  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/seN4Ie9KRpS4_BrRgCl8mw/zh-cn_image_0000002810526516.png) 
 
 | midnightblue  | #191970  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/gCMHq3beS6OqPYnlJwqSeA/zh-cn_image_0000002838486449.png) 
 
 | mintcream  | #f5fffa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/gdbBsfizQFW1ry-C9hHTmA/zh-cn_image_0000002810366522.png) 
 
 | mistyrose  | #ffe4e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/alYLxTFNRMCchQwMCBqw6w/zh-cn_image_0000002838526421.png) 
 
 | moccasin  | #ffe4b5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/qW8g0dSYQqepDBorWj3wyw/zh-cn_image_0000002810526518.png) 
 
 | navajowhite  | #ffdead  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/a083iRjSSSeBswaH-CFFnw/zh-cn_image_0000002838486451.png) 
 
 | navy  | #000080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/eCrBTcqMT0i8Bh2U5mbgbA/zh-cn_image_0000002810366524.png) 
 
 | oldlace  | #fdf5e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/inmThscyQMexkE2JJ0JKrg/zh-cn_image_0000002838526423.png) 
 
 | olive  | #808000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/oBBvsbibTwudktifatIFgA/zh-cn_image_0000002810526520.png) 
 
 | olivedrab  | #6b8e23  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/2JIbw5ZZROGQhoe0oEbbHA/zh-cn_image_0000002838486453.png) 
 
 | orange  | #ffa500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/ISFBfOqEQl6LPvUJ_k-CWw/zh-cn_image_0000002810366526.png) 
 
 | orangered  | #ff4500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/A9Kil8kpS5WoDFZJrbC_gQ/zh-cn_image_0000002838526425.png) 
 
 | orchid  | #da70d6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/BcTbxzC4R26G602UeJhq0Q/zh-cn_image_0000002810526522.png) 
 
 | palegoldenrod  | #eee8aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/WbIjLq-mRQ6cZAb1_ZkXZA/zh-cn_image_0000002838486455.png) 
 
 | palegreen  | #98fb98  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/jvQRCBXjTM-O2dwbVbbdDg/zh-cn_image_0000002810366528.png) 
 
 | paleturquoise  | #afeeee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/rW3XK89ORpO2IhqG5HLtbQ/zh-cn_image_0000002838526427.png) 
 
 | palevioletred  | #db7093  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/3N0DLDa2S4qwST_BtV_AmA/zh-cn_image_0000002810526524.png) 
 
 | papayawhip  | #ffefd5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/_z9xLotkTeqJBymjT0-t_Q/zh-cn_image_0000002838486457.png) 
 
 | peachpuff  | #ffdab9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/TEVIxBPZSPmmKhJ9Rp8ayQ/zh-cn_image_0000002810366530.png) 
 
 | peru  | #cd853f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/0a0z8RART6mx_j3G-MwjNA/zh-cn_image_0000002838526429.png) 
 
 | pink  | #ffc0cb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/5laZRAHTR8GuYHxU4IBU7g/zh-cn_image_0000002810526526.png) 
 
 | plum  | #dda0dd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/9dVZ_i2KRkyO4R0gAE2rAw/zh-cn_image_0000002838486459.png) 
 
 | powderblue  | #b0e0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/eZv-2IUCTPuFVAI9Sp6qNA/zh-cn_image_0000002810366532.png) 
 
 | purple  | #800080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/z_yZSCHPT_yy-oUlJdBZJQ/zh-cn_image_0000002838526431.png) 
 
 | rebeccapurple  | #663399  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/yzWLmHqPQVmhu3STJeJAYg/zh-cn_image_0000002810526528.png) 
 
 | red  | #ff0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/DCkiraP7QX6vuDYZtrDNmg/zh-cn_image_0000002838486461.png) 
 
 | rosybrown  | #bc8f8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/r0lVmPFySxGlbMwoLWgnXg/zh-cn_image_0000002810366534.png) 
 
 | royalblue  | #4169e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/8sSrDRFmQVSTl64Dg6Paxw/zh-cn_image_0000002838526433.png) 
 
 | saddlebrown  | #8b4513  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/n-k_RuSAS1yHUHY8YOjX8Q/zh-cn_image_0000002810526530.png) 
 
 | salmon  | #fa8072  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/-DSN-R79T9Sd96RTvPvWgg/zh-cn_image_0000002838486463.png) 
 
 | sandybrown  | #f4a460  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/-ejKrmPBTQyk84PPcrzZgw/zh-cn_image_0000002810366536.png) 
 
 | seagreen  | #2e8b57  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/3XjeSHhNTNa1-ywieByB5w/zh-cn_image_0000002838526435.png) 
 
 | seashell  | #fff5ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/PqlXmLOTS0Kab_h_5i6lxA/zh-cn_image_0000002810526532.png) 
 
 | sienna  | #a0522d  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/Unn9tNwjSICAUuhh3n3aYg/zh-cn_image_0000002838486465.png) 
 
 | silver  | #c0c0c0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/2vzHzicbTHqQm4-C_6ughw/zh-cn_image_0000002810366538.png) 
 
 | skyblue  | #87ceeb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/BNAh3aUkQK2mBewjURTD6A/zh-cn_image_0000002838526437.png) 
 
 | slateblue  | #6a5acd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/imzTIj9HTaqsHgQ7uvUAUQ/zh-cn_image_0000002810526534.png) 
 
 | slategray  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/pkGSwGeXSFitu4tJZYzvHA/zh-cn_image_0000002838486467.png) 
 
 | slategrey  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/LtFEEKNJQDWTCqUExEjABA/zh-cn_image_0000002838486467.png) 
 
 | snow  | #fffafa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/e61rgh6RRM-VUpikC5sQMg/zh-cn_image_0000002810366540.png) 
 
 | springgreen  | #00ff7f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/RRyZ1TflR86NQjXq3i_Mrw/zh-cn_image_0000002838526439.png) 
 
 | steelblue  | #4682b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/m5spEyykQ_OhxxA27-OJNg/zh-cn_image_0000002810526536.png) 
 
 | tan  | #d2b48c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/VNaPcAX9T9OngoOhfT_jpQ/zh-cn_image_0000002838486469.png) 
 
 | teal  | #008080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/oeYCSrooT82DrpyQKDOLxA/zh-cn_image_0000002810366542.png) 
 
 | thistle  | #d8bfd8  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/g24LWagmRlKjV6aORFa_bw/zh-cn_image_0000002838526441.png) 
 
 | tomato  | #ff6347  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/rO7RC8RNRtq1OjSPoi476w/zh-cn_image_0000002810526538.png) 
 
 | turquoise  | #40e0d0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/N2KbmCNnR7Cs1oFFm5z_Sw/zh-cn_image_0000002838486471.png) 
 
 | violet  | #ee82ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/YxsKB4sbRnWxJVa8rjcNgQ/zh-cn_image_0000002810366544.png) 
 
 | wheat  | #f5deb3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/cNJiAUKBR5W5MJbsZsY-Cw/zh-cn_image_0000002838526443.png) 
 
 | white  | #ffffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/-gBEfydpQLeL8qTCNrxHUg/zh-cn_image_0000002810526540.png) 
 
 | whitesmoke  | #f5f5f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/rKBrWHrXTviRa0ls0DRD9w/zh-cn_image_0000002838486473.png) 
 
 | yellow  | #ffff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/4MaVPcbiQSy49InQCCCJbg/zh-cn_image_0000002810366546.png) 
 
 | yellowgreen  | #9acd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/QAajOVJiRKOsr6GUqjOGMQ/zh-cn_image_0000002838526445.png)
