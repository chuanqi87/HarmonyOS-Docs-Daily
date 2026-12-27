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
  
  
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/fkKydnDLQKSGeJinOh459g/note_3.0-zh-cn.png) 
 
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
  
 | aliceblue  | #f0f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/ernLUSuGQW6Wq8jbXX1rhA/zh-cn_image_0000002815740574.png) 
 
 | antiquewhite  | #faebd7  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/FSUvn70QQR2__g9vo_s6DA/zh-cn_image_0000002815580604.png) 
 
 | aqua  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/c9rdwmPZRiyAnIpIBuiVbw/zh-cn_image_0000002843860345.png) 
 
 | aquamarine  | #7fffd4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/0jtCSkq2QBaDTcuZgolCgA/zh-cn_image_0000002843780365.png) 
 
 | azure  | #f0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/vS3c9s45Tm657JqA2n2q4A/zh-cn_image_0000002815740576.png) 
 
 | beige  | #f5f5dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/gGmM4OqfSQOW-3dgSRHQow/zh-cn_image_0000002815580606.png) 
 
 | bisque  | #ffe4c4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/p4PzwXQfSAOqGZr4x6I6oA/zh-cn_image_0000002843860347.png) 
 
 | black  | #000000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/HGDqxcasR4yxcZvdfB-27w/zh-cn_image_0000002843780367.png) 
 
 | blanchedalmond  | #ffebcd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/lTpa_RQLSQGnTdfAzyGpiA/zh-cn_image_0000002815740578.png) 
 
 | blue  | #0000ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/R5qflbhwTcu8JLBl367YHw/zh-cn_image_0000002815580608.png) 
 
 | blueviolet  | #8a2be2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/V9m1P-j-RWeL_U_MhBGfWg/zh-cn_image_0000002843860349.png) 
 
 | brown  | #a52a2a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/do9-yZaYQ4-GEbbU0JCtqQ/zh-cn_image_0000002843780369.png) 
 
 | burlywood  | #deB887  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/rwqJyvNNRuG1WxzKpyj1tA/zh-cn_image_0000002815740580.png) 
 
 | cadetblue  | #5f9ea0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/YI6_CpxOTgmrmfXJk2d6rg/zh-cn_image_0000002815580610.png) 
 
 | chartreuse  | #7fff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/rYDbFKWaSl-MIBGR9c6CUA/zh-cn_image_0000002843860351.png) 
 
 | chocolate  | #d2691e  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/4DDJ-rYOSlexR8vtCuz2jA/zh-cn_image_0000002843780371.png) 
 
 | coral  | #ff7f50  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/DjtLeCi2RCaWwnmHJyRfYw/zh-cn_image_0000002815740582.png) 
 
 | cornflowerblue  | #6495ed  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/BWcb6LjIQ7K_jTsy9LuWFQ/zh-cn_image_0000002815580612.png) 
 
 | cornsilk  | #fff8dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/Y-_ivf08RuuHWf3glm_b9g/zh-cn_image_0000002843860353.png) 
 
 | crimson  | #dc143c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/yU4crIhXQ9uNG2mKGhANig/zh-cn_image_0000002843780373.png) 
 
 | cyan  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/IBSMvBo4R7mqyn8I8CVVnQ/zh-cn_image_0000002815740584.png) 
 
 | darkblue  | #00008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/KvVmX_3WQjaHlFYLkiWc-g/zh-cn_image_0000002815580614.png) 
 
 | darkcyan  | #008b8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/cIyFTt2ZSzKS0GQQrP52vw/zh-cn_image_0000002843860355.png) 
 
 | darkgoldenrod  | #b8860b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/1eNqHSPkQfyGIeMWvNzKcw/zh-cn_image_0000002843780375.png) 
 
 | darkgray  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/8qDt8_VTRuur7zvyNhYrSA/zh-cn_image_0000002815740586.png) 
 
 | darkgreen  | #006400  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/ra7ukLCBTTu9QIrmqLawOw/zh-cn_image_0000002815580616.png) 
 
 | darkgrey  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/HQSSkU5LQSOekwZOW61Yqg/zh-cn_image_0000002843860357.png) 
 
 | darkkhaki  | #bdb76b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/QW0F--H3TLu7mniE-jhnTg/zh-cn_image_0000002843780377.png) 
 
 | darkmagenta  | #8b008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/bH-g0w9OSZil0Ok-uIwFfA/zh-cn_image_0000002815740588.png) 
 
 | darkolivegreen  | #556b2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/CvhoDeazR-O4NN9_tarRJw/zh-cn_image_0000002815580618.png) 
 
 | darkorange  | #ff8c00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/nxoRLRcOQjWF-1OEAxxbmQ/zh-cn_image_0000002843860359.png) 
 
 | darkorchid  | #9932cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/n-Z3Pj1jRpORxKy7fd8OYg/zh-cn_image_0000002843780379.png) 
 
 | darkred  | #8b0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/WnYhiOXTQBy_SKzCeXz2xQ/zh-cn_image_0000002815740590.png) 
 
 | darksalmon  | #e9967a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/nwVtkJHLTNaFF9NEyfsCTA/zh-cn_image_0000002815580620.png) 
 
 | darkseagreen  | #8fbc8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/wGgdlcCyRBiBIEkzWftIlA/zh-cn_image_0000002843860361.png) 
 
 | darkslateblue  | #483d8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/aSqUgJyjRly5_wMwuf_bPQ/zh-cn_image_0000002843780381.png) 
 
 | darkslategray  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/UXylLGs0SIWB3j7wl_JwJA/zh-cn_image_0000002815740592.png) 
 
 | darkslategrey  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/U9hnM-BWTN2yjDZGdOXktQ/zh-cn_image_0000002815580622.png) 
 
 | darkturquoise  | #00ced1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/A1E-LVSyRJ6pn6DliMUgbg/zh-cn_image_0000002843860363.png) 
 
 | darkviolet  | #9400d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/O-dg2dWNTjy-CDAIx-FXIw/zh-cn_image_0000002843780383.png) 
 
 | deeppink  | #ff1493  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/TyJQCDemR3WBzdPQFg37tQ/zh-cn_image_0000002815740594.png) 
 
 | deepskyblue  | #00bfff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/W1MJfnsHTMOhsKsrKsym9Q/zh-cn_image_0000002815580624.png) 
 
 | dimgray  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/OTTXircxQ3WabJPEqFpKNQ/zh-cn_image_0000002843860365.png) 
 
 | dimgrey  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/MGia0UXBTluM4lbIMzOuog/zh-cn_image_0000002843780385.png) 
 
 | dodgerblue  | #1e90ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/vNgYqndnQb6K1Fs_q2rvCA/zh-cn_image_0000002815740596.png) 
 
 | firebrick  | #b22222  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/7BLy4RneTXGQj_qP4nDB1w/zh-cn_image_0000002815580626.png) 
 
 | floralwhite  | #fffaf0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/hOsVf_MZRpCXaZkqtql2SA/zh-cn_image_0000002843860367.png) 
 
 | forestgreen  | #228b22  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/d3q07FF1TxG9crIJ5VaNdw/zh-cn_image_0000002843780387.png) 
 
 | fuchsia  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/ZY-YNn7SRDqMQZHIZd8wtA/zh-cn_image_0000002815740598.png) 
 
 | gainsboro  | #dcdcdc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/aJdyLJziSRGk9D5emzulIA/zh-cn_image_0000002815580628.png) 
 
 | ghostwhite  | #f8f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/IwlTQuauRP-p47-1PE_dTg/zh-cn_image_0000002843860369.png) 
 
 | gold  | #ffd700  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/eyNr6hrZSpGYA9mRlkuxFg/zh-cn_image_0000002843780389.png) 
 
 | goldenrod  | #daa520  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/APH8CBJsTramZnBovnnZQw/zh-cn_image_0000002815740600.png) 
 
 | gray  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/l2_oMhdgSdesXgBD9vH5pw/zh-cn_image_0000002815580630.png) 
 
 | green  | #008000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/UhTwyUdQSr-CBbTTmhc-fg/zh-cn_image_0000002843860371.png) 
 
 | greenyellow  | #adff2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/jAzJoVazREOujikkcuy8Ew/zh-cn_image_0000002843780391.png) 
 
 | grey  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/SuvlvbMiQ_2a5Ozn8YDuZw/zh-cn_image_0000002815740602.png) 
 
 | honeydew  | #f0fff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/5Nx29-39To-oCLEwtg7vAg/zh-cn_image_0000002815580632.png) 
 
 | hotpink  | #ff69b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/vdQ47y7_Q5mwCX6Xgm99Vw/zh-cn_image_0000002843860373.png) 
 
 | indianred  | #cd5c5c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/SDyKs61eRJy6vv11XzrbeA/zh-cn_image_0000002843780393.png) 
 
 | indigo  | #4b0082  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/zdnBHF89TVuY4WZTLKaKSw/zh-cn_image_0000002815740604.png) 
 
 | ivory  | #fffff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/Z1kbIYFTT_6gYl1DV0-OmA/zh-cn_image_0000002815580634.png) 
 
 | khaki  | #f0e68c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/ncySd8-GSGWxQOhpbbsr2g/zh-cn_image_0000002843860375.png) 
 
 | lavender  | #e6e6fa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/E53XC8gNSWSpD_Rft30czw/zh-cn_image_0000002843780395.png) 
 
 | lavenderblush  | #fff0f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/hELMv1LSTsqpyKsJX4AE5A/zh-cn_image_0000002815740606.png) 
 
 | lawngreen  | #7cfc00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/_B64P4idQ8GDKUSHNrZfjg/zh-cn_image_0000002815580636.png) 
 
 | lemonchiffon  | #fffacd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/wie2ooBnQDWpVIfg89ru9w/zh-cn_image_0000002843860377.png) 
 
 | lightblue  | #add8e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/Q_40kdAnSVC-Zuzrc7QGqg/zh-cn_image_0000002843780397.png) 
 
 | lightcoral  | #f08080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/0NcigA6FTqyM_g8Fk1AHmw/zh-cn_image_0000002815740608.png) 
 
 | lightcyan  | #e0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/K7GZ3pyLS0CzDQBV2mAFOw/zh-cn_image_0000002815580638.png) 
 
 | lightgoldenrodyellow  | #fafad2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/G3CD2CwIT4iTuVtRfFHKyg/zh-cn_image_0000002843860379.png) 
 
 | lightgray  | #d3d3d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/FLiTKAJ0TvSAh7IY_hstIA/zh-cn_image_0000002843780399.png) 
 
 | lightgreen  | #90ee90  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/2yVsOs5-QPmxflkGswXwFQ/zh-cn_image_0000002815740610.png) 
 
 | lightpink  | #ffb6c1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/5qo6N056Ram-2rUH7CR72Q/zh-cn_image_0000002815580640.png) 
 
 | lightsalmon  | #ffa07a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/MCBPb8OjSLeld3pJQJ6HFA/zh-cn_image_0000002843860381.png) 
 
 | lightseagreen  | #20b2aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/71ItdPeFSYWRyWwANYi7hQ/zh-cn_image_0000002843780401.png) 
 
 | lightskyblue  | #87cefa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/gKazwBu0RSOZ6VfxrlATXA/zh-cn_image_0000002815740612.png) 
 
 | lightslategray  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/pSlbdZd5S36kLn3BOF_AJA/zh-cn_image_0000002815580642.png) 
 
 | lightslategrey  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/hvxsytnbRh2Gd1JZomSZ_g/zh-cn_image_0000002843860383.png) 
 
 | lightsteelblue  | #b0c4de  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/yLar_v2uS2uFbdyW6oC76Q/zh-cn_image_0000002843780403.png) 
 
 | lightyellow  | #ffffe0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/OXX-Uh5TSnCfSXTJqaKTAg/zh-cn_image_0000002815740614.png) 
 
 | lime  | #00ff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/InkX8PEGTlONHTkmn0jDSA/zh-cn_image_0000002815580644.png) 
 
 | limegreen  | #32cd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/sCRlFsDhTgyE8sKfIW-vQg/zh-cn_image_0000002843860385.png) 
 
 | linen  | #faf0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/nTMp2Me6Sx2_UUM6LbyoDA/zh-cn_image_0000002843780405.png) 
 
 | magenta  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/dZKvRB25RqaeWRyIxLKYgA/zh-cn_image_0000002815740616.png) 
 
 | maroon  | #800000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/c2aXRV34Rq2vwQJfoRRDNg/zh-cn_image_0000002815580646.png) 
 
 | mediumaquamarine  | #66cdaa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/_R0E4K1KTaSxbtozvax4Ag/zh-cn_image_0000002843860387.png) 
 
 | mediumblue  | #0000cd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/Oelk2_uFRFuivyoK5dE6Eg/zh-cn_image_0000002843780407.png) 
 
 | mediumorchid  | #ba55d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/_36Cb8jFQu6-XZIYooKHfg/zh-cn_image_0000002815740618.png) 
 
 | mediumpurple  | #9370db  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/EQ4gsEOoR46iJW_aYIaNbw/zh-cn_image_0000002815580648.png) 
 
 | mediumseagreen  | #3cb371  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/l1LtUJ8TQW-KWFJEqmSxcg/zh-cn_image_0000002843860389.png) 
 
 | mediumslateblue  | #7b68ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/coPfs-joS3OKt95nxl4Csw/zh-cn_image_0000002843780409.png) 
 
 | mediumspringgreen  | #00fa9a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/a8czf8DaRVqHpaJ7JKl0JQ/zh-cn_image_0000002815740620.png) 
 
 | mediumturquoise  | #48d1cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/NQCF0Pu3TJOkGOROZlLmzA/zh-cn_image_0000002815580650.png) 
 
 | mediumvioletred  | #c71585  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/u9KEo9rHRjWBk71qzPapWQ/zh-cn_image_0000002843860391.png) 
 
 | midnightblue  | #191970  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/TC3LjCRwSi-iSM8A0D1EkQ/zh-cn_image_0000002843780411.png) 
 
 | mintcream  | #f5fffa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/mQZgNMRwT5WjMLaLbctvhg/zh-cn_image_0000002815740622.png) 
 
 | mistyrose  | #ffe4e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/IXvvf1SCQ8W5EKiY4KpCtQ/zh-cn_image_0000002815580652.png) 
 
 | moccasin  | #ffe4b5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/cNuhuXnoS06wvedmajRbmA/zh-cn_image_0000002843860393.png) 
 
 | navajowhite  | #ffdead  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/Uj61b5TGS56VTT-Cr-I39A/zh-cn_image_0000002843780413.png) 
 
 | navy  | #000080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/Pgnh5EhMRAmqzTR-9FR1wA/zh-cn_image_0000002815740624.png) 
 
 | oldlace  | #fdf5e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/epVLipdiQvSswBQcKVhIGA/zh-cn_image_0000002815580654.png) 
 
 | olive  | #808000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/4ex12sSMSeOn9ZcJt4wVHQ/zh-cn_image_0000002843860395.png) 
 
 | olivedrab  | #6b8e23  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/AHHYcOXjTUSqUp_H2dKpFw/zh-cn_image_0000002843780415.png) 
 
 | orange  | #ffa500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/c5VPD7zFSfC0dxUosZ3xVQ/zh-cn_image_0000002815740626.png) 
 
 | orangered  | #ff4500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/PP3sY7Y8TvyOO48hAQgxEQ/zh-cn_image_0000002815580656.png) 
 
 | orchid  | #da70d6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/yc33_SFZR560NoO_1NRtyA/zh-cn_image_0000002843860397.png) 
 
 | palegoldenrod  | #eee8aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/FE43TFWBSXmsCNKipCNAxQ/zh-cn_image_0000002843780417.png) 
 
 | palegreen  | #98fb98  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/hcHCLRxuRPSQsUIj0DCkKQ/zh-cn_image_0000002815740628.png) 
 
 | paleturquoise  | #afeeee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/quVpgubySNS203TziDlQ3g/zh-cn_image_0000002815580658.png) 
 
 | palevioletred  | #db7093  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/V3CJmbKNTfe5XEngIAWF7w/zh-cn_image_0000002843860399.png) 
 
 | papayawhip  | #ffefd5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/LFABRpSYSLG3cWGEI_6geA/zh-cn_image_0000002843780419.png) 
 
 | peachpuff  | #ffdab9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/Qb9Tj3x1Tzu8lyAIMQhmCg/zh-cn_image_0000002815740630.png) 
 
 | peru  | #cd853f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/732r0g2GQvCucabRUYMJJQ/zh-cn_image_0000002815580660.png) 
 
 | pink  | #ffc0cb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/obXLLHemT2ufyLtLFJnqOw/zh-cn_image_0000002843860401.png) 
 
 | plum  | #dda0dd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/X5SFjuXZSg-dyAjJYlU7xw/zh-cn_image_0000002843780421.png) 
 
 | powderblue  | #b0e0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/llx2XCKjRReBj1d6C1Eccw/zh-cn_image_0000002815740632.png) 
 
 | purple  | #800080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/Vfsk3hzpTWSAMrY2pwVm8A/zh-cn_image_0000002815580662.png) 
 
 | rebeccapurple  | #663399  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/fvZzFSLtSDqYlTLOfFg46w/zh-cn_image_0000002843860403.png) 
 
 | red  | #ff0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/Lai-xP5LTu-YJV32IftaEA/zh-cn_image_0000002843780423.png) 
 
 | rosybrown  | #bc8f8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/cbS5fhUARB-BAjE53qGexQ/zh-cn_image_0000002815740634.png) 
 
 | royalblue  | #4169e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/sK3rUU1ITJCEX4j5WOcEvQ/zh-cn_image_0000002815580664.png) 
 
 | saddlebrown  | #8b4513  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/g7tEWGWOSz2GVrBuFp8sVQ/zh-cn_image_0000002843860405.png) 
 
 | salmon  | #fa8072  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/OIlR8HVXRb6scbDNdnqxVQ/zh-cn_image_0000002843780425.png) 
 
 | sandybrown  | #f4a460  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/nGOzXHV4SGqBg1ManXYh2g/zh-cn_image_0000002815740636.png) 
 
 | seagreen  | #2e8b57  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/_03BTrN_TW-2rYBCcpKLtg/zh-cn_image_0000002815580666.png) 
 
 | seashell  | #fff5ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/5CuuZLpuR3a4pMF7HOnRBA/zh-cn_image_0000002843860407.png) 
 
 | sienna  | #a0522d  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/pXOVM5qmRbitPmfh0yZWmA/zh-cn_image_0000002843780427.png) 
 
 | silver  | #c0c0c0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/hhiFPL5qRTGLJEZqZd2ibw/zh-cn_image_0000002815740638.png) 
 
 | skyblue  | #87ceeb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/ijnYu442QNOXqtxrTvltYg/zh-cn_image_0000002815580668.png) 
 
 | slateblue  | #6a5acd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/0Mexj3AYQjSD57hmCdhTcA/zh-cn_image_0000002843860409.png) 
 
 | slategray  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/WtZVyUi8RW-EcKp8cE3xGA/zh-cn_image_0000002843780429.png) 
 
 | slategrey  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/otjcvNSxSPOMIiq0qq9wCA/zh-cn_image_0000002843780429.png) 
 
 | snow  | #fffafa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/8CngctXJSm6VrT2LbhK8sg/zh-cn_image_0000002815740640.png) 
 
 | springgreen  | #00ff7f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/0L1sfaVqSRmlg0jYjp7vzA/zh-cn_image_0000002815580670.png) 
 
 | steelblue  | #4682b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/PmIusrsQQHSIBAfzlua8GQ/zh-cn_image_0000002843860411.png) 
 
 | tan  | #d2b48c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/dXdoWCnQRn65pbhHtO-TAQ/zh-cn_image_0000002843780431.png) 
 
 | teal  | #008080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/uhu7vmI1TNWUi2qhGSKWfw/zh-cn_image_0000002815740642.png) 
 
 | thistle  | #d8bfd8  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/77UwltMYQ7SW3eK8CdddLw/zh-cn_image_0000002815580672.png) 
 
 | tomato  | #ff6347  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/P9hBxUzZSXytCY8ArkxKag/zh-cn_image_0000002843860413.png) 
 
 | turquoise  | #40e0d0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/af0R20tHS2iwZ3m5FNzBlA/zh-cn_image_0000002843780433.png) 
 
 | violet  | #ee82ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/nWTFuKe4Rbq16sCwikTDIg/zh-cn_image_0000002815740644.png) 
 
 | wheat  | #f5deb3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/hH52_nbfT0ayFMJA4M2RuA/zh-cn_image_0000002815580674.png) 
 
 | white  | #ffffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/yl9ovMqRRhGLZzPYKm6IlA/zh-cn_image_0000002843860415.png) 
 
 | whitesmoke  | #f5f5f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/bam31pBPTiiQj9z3cpo5jQ/zh-cn_image_0000002843780435.png) 
 
 | yellow  | #ffff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/0APJFm_-SB2UOnC1uj3TZQ/zh-cn_image_0000002815740646.png) 
 
 | yellowgreen  | #9acd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/S4BZeMULR0qIh-L_whXulA/zh-cn_image_0000002815580676.png)
