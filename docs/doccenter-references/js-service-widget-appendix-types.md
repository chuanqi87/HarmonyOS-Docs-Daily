[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-service-widget-appendix-types)

[]()[]()  
# 数据类型说明
 

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/WimCkRPzRVC3lVgKdrWH5w/note_3.0-zh-cn.png) 
 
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
  
 | aliceblue  | #f0f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/LN2XyYlLRiG-dhKB9IZ18Q/zh-cn_image_0000002793039714.png) 
 
 | antiquewhite  | #faebd7  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/ePTX2gD4QKGBfsjdt_q6aQ/zh-cn_image_0000002792879742.png) 
 
 | aqua  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/0Jl1w2yDQSCSpn8o_wguFg/zh-cn_image_0000002821839647.png) 
 
 | aquamarine  | #7fffd4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/FpsRQ5GiQ6iT98vv2Xtg5g/zh-cn_image_0000002821759649.png) 
 
 | azure  | #f0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/1C3LaoYMR4WEVRmJU732fA/zh-cn_image_0000002793039716.png) 
 
 | beige  | #f5f5dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/J0dmsaQrTPyEAcvJDWqYKA/zh-cn_image_0000002792879744.png) 
 
 | bisque  | #ffe4c4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/h2CtTPb3SB-1ri7gWBU3KA/zh-cn_image_0000002821839649.png) 
 
 | black  | #000000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/xjWg0Y66RqGZSfOoOLAZqg/zh-cn_image_0000002821759651.png) 
 
 | blanchedalmond  | #ffebcd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/-uolV4h1QrKPo7uXOe7W3Q/zh-cn_image_0000002793039718.png) 
 
 | blue  | #0000ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/W-OyA1wkTmKki5IG4i35qQ/zh-cn_image_0000002792879746.png) 
 
 | blueviolet  | #8a2be2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/l5lcS73KSm-IyUlVY5CnOw/zh-cn_image_0000002821839651.png) 
 
 | brown  | #a52a2a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/DJMixFP2SX-o_RarrQHe2Q/zh-cn_image_0000002821759653.png) 
 
 | burlywood  | #deb887  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/Bxmyc_ePR9assSHbHHf-tw/zh-cn_image_0000002793039720.png) 
 
 | cadetblue  | #5f9ea0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/xTUW8Bf1TGWk7x-lzrvNeQ/zh-cn_image_0000002792879748.png) 
 
 | chartreuse  | #7fff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/wa3oOOYSTWWSyISZ9Uqv8w/zh-cn_image_0000002821839653.png) 
 
 | chocolate  | #d2691e  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/mwDhQZQARF-HzTMilrPoUQ/zh-cn_image_0000002821759655.png) 
 
 | coral  | #ff7f50  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/eX3gfG0dQcS43h3LlWM2LA/zh-cn_image_0000002793039724.png) 
 
 | cornflowerblue  | #6495ed  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/enKinbKdS5aJAKGPbft3aQ/zh-cn_image_0000002792879750.png) 
 
 | cornsilk  | #fff8dc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/SC9taW7OR3KPpoDAi9CXLQ/zh-cn_image_0000002821839655.png) 
 
 | crimson  | #dc143c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/DezB7myoR0e-S9RkrEvzkA/zh-cn_image_0000002821759657.png) 
 
 | cyan  | #00ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/Z2jNFJxtTQmuvIgjwDFmCA/zh-cn_image_0000002793039726.png) 
 
 | darkblue  | #00008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/hB9JR-kySAa2Ig4cDXQ-9w/zh-cn_image_0000002792879752.png) 
 
 | darkcyan  | #008b8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/xNh5z1tTSgGLKG2ZfpRBFA/zh-cn_image_0000002821839657.png) 
 
 | darkgoldenrod  | #b8860b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/HDGwbJJzQiSsJVoi7iYGHw/zh-cn_image_0000002821759659.png) 
 
 | darkgray  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/QFDVVFHUTDilVQdJJHliSA/zh-cn_image_0000002793039728.png) 
 
 | darkgreen  | #006400  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/Cgfn7EGXQ92AI8xfb75-TQ/zh-cn_image_0000002792879754.png) 
 
 | darkgrey  | #a9a9a9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/zWogCwo6SZKnug5IaKtz-w/zh-cn_image_0000002821839659.png) 
 
 | darkkhaki  | #bdb76b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/1i44UcXqR7GE8WSZ9wYvPg/zh-cn_image_0000002821759661.png) 
 
 | darkmagenta  | #8b008b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/j1Q6ClIHTEeKB44vesdi9Q/zh-cn_image_0000002793039730.png) 
 
 | darkolivegreen  | #556b2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/v1SPkNNtSna2gPhT5Deukw/zh-cn_image_0000002792879756.png) 
 
 | darkorange  | #ff8c00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/I5sar5K1Qc63lypaIg7mYw/zh-cn_image_0000002821839661.png) 
 
 | darkorchid  | #9932cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/Ctq8t6l9RLSnKjvwLHVhcw/zh-cn_image_0000002821759663.png) 
 
 | darkred  | #8b0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/PjeXLrg0Q_uAhEowlb-0yA/zh-cn_image_0000002793039732.png) 
 
 | darksalmon  | #e9967a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/m7E28WjGRIKZG-n3LQ87vA/zh-cn_image_0000002792879758.png) 
 
 | darkseagreen  | #8fbc8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/qrBB3qe7Qt6TvzvsGDw69g/zh-cn_image_0000002821839663.png) 
 
 | darkslateblue  | #483d8b  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/IHzZc-0gRmyy4ZZUQH8TxA/zh-cn_image_0000002821759665.png) 
 
 | darkslategray  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/FVf2kZiEQlGUytt0miIGMA/zh-cn_image_0000002793039734.png) 
 
 | darkslategrey  | #2f4f4f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/uJstfdvhSCyVZHups5iBrg/zh-cn_image_0000002792879760.png) 
 
 | darkturquoise  | #00ced1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/M_63AOtNRYy5p-7ToVr-Ww/zh-cn_image_0000002821839665.png) 
 
 | darkviolet  | #9400d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/t7h4tLjPTQqJ0LV6ACZB1w/zh-cn_image_0000002821759667.png) 
 
 | deeppink  | #ff1493  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/4xt4i2_yT1GnS8uc3_5tLA/zh-cn_image_0000002793039736.png) 
 
 | deepskyblue  | #00bfff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/hyNB-9USR9W28sxRN8sAgA/zh-cn_image_0000002792879762.png) 
 
 | dimgray  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/KJ7GSUSoTsWMylM4_crbBg/zh-cn_image_0000002821839667.png) 
 
 | dimgrey  | #696969  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/WP2dOB9eSBKd54gyR2nfRA/zh-cn_image_0000002821759669.png) 
 
 | dodgerblue  | #1e90ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/hOZ-e5DTSVSslExxkDcxkg/zh-cn_image_0000002793039738.png) 
 
 | firebrick  | #b22222  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/rKkyP-SnRZaoKWqMxxH_xw/zh-cn_image_0000002792879764.png) 
 
 | floralwhite  | #fffaf0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/iPP9qrz5TG6FfiK1OA3pJA/zh-cn_image_0000002821839669.png) 
 
 | forestgreen  | #228b22  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/QV5Ncm3LSzmd39Rp5Bo-rw/zh-cn_image_0000002821759671.png) 
 
 | fuchsia  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/Dojkxg4fT8yMn6QFXvT9Cg/zh-cn_image_0000002793039740.png) 
 
 | gainsboro  | #dcdcdc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/JtkH-V-PS8uyHdT1h6Wvhw/zh-cn_image_0000002792879766.png) 
 
 | ghostwhite  | #f8f8ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/IBJCzVmqR6mqs_2-JMT9_A/zh-cn_image_0000002821839671.png) 
 
 | gold  | #ffd700  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/ChYbv1xxSTOzO36XPVLpUA/zh-cn_image_0000002821759673.png) 
 
 | goldenrod  | #daa520  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/20-48qAuSSGMTvVu10op2Q/zh-cn_image_0000002793039742.png) 
 
 | gray  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/rmZXWbv9Tm6susVyo8F4QA/zh-cn_image_0000002792879768.png) 
 
 | green  | #008000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/DMPkREpVQ16ZAIK1D-C5Vw/zh-cn_image_0000002821839673.png) 
 
 | greenyellow  | #adff2f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/SLniU7MvThiCnWR4X__nZQ/zh-cn_image_0000002821759675.png) 
 
 | grey  | #808080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/PV9COJDqQZeOwT4EAAcawg/zh-cn_image_0000002793039744.png) 
 
 | honeydew  | #f0fff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/vO4ENBFVRTyTeM1NeOIr0w/zh-cn_image_0000002792879770.png) 
 
 | hotpink  | #ff69b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/4SAF3zV4RESXvqXlr8Mwxw/zh-cn_image_0000002821839675.png) 
 
 | indianred  | #cd5c5c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/JPqtJsyuT1iRVjEXybokIg/zh-cn_image_0000002821759677.png) 
 
 | indigo  | #4b0082  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/8ln5kUm2SmWfN5D7PokE8w/zh-cn_image_0000002793039746.png) 
 
 | ivory  | #fffff0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/ghiW7TrYRtmJKzKA6uhmSg/zh-cn_image_0000002792879772.png) 
 
 | khaki  | #f0e68c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/K_LmxN5_QCWSRjHgNTBiGg/zh-cn_image_0000002821839677.png) 
 
 | lavender  | #e6e6fa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/VWxcqmwoRCaNZMYi_r0fmQ/zh-cn_image_0000002821759679.png) 
 
 | lavenderblush  | #fff0f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/N9CzPBCZRleBkd8wH31Wew/zh-cn_image_0000002793039748.png) 
 
 | lawngreen  | #7cfc00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/IA3dRwdVRBmiIHUOIJCWaw/zh-cn_image_0000002792879774.png) 
 
 | lemonchiffon  | #fffacd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/A74S93l4SGqVtzVYKsyLnw/zh-cn_image_0000002821839679.png) 
 
 | lightblue  | #add8e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/BL56TbzOTLiXbvId2wlt9w/zh-cn_image_0000002821759681.png) 
 
 | lightcoral  | #f08080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/Vb4lZvrmQ1KTi8M3HSYYPQ/zh-cn_image_0000002793039750.png) 
 
 | lightcyan  | #e0ffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/KA2Bd0F4S8WMyAK2IffzBw/zh-cn_image_0000002792879776.png) 
 
 | lightgoldenrodyellow  | #fafad2  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/uWIxXwvGT9Oa-gz4hRszqQ/zh-cn_image_0000002821839681.png) 
 
 | lightgray  | #d3d3d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/ts9DwbdnTByNqWQO8MC1gw/zh-cn_image_0000002821759683.png) 
 
 | lightgreen  | #90ee90  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/j4Z4amymSRmC6pMZgottJg/zh-cn_image_0000002793039752.png) 
 
 | lightpink  | #ffb6c1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/cns-buQKTNyHvfZRioZ2xQ/zh-cn_image_0000002792879778.png) 
 
 | lightsalmon  | #ffa07a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/2qQXz--eR_CusJdA78_1Sw/zh-cn_image_0000002821839685.png) 
 
 | lightseagreen  | #20b2aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/hFfbjjrbRL6xU1WwcuWPHg/zh-cn_image_0000002821759685.png) 
 
 | lightskyblue  | #87cefa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/lnQOFrkHTBq-vd0YFkhgCA/zh-cn_image_0000002793039754.png) 
 
 | lightslategray  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/o2jdiwznS7qHt8t_3RKMWg/zh-cn_image_0000002792879780.png) 
 
 | lightslategrey  | #778899  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/VqpWPtGRRvOXmdqmBiT6dA/zh-cn_image_0000002821839687.png) 
 
 | lightsteelblue  | #b0c4de  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/wRHVYv40Tk6BS0UgCTiXoQ/zh-cn_image_0000002821759687.png) 
 
 | lightyellow  | #ffffe0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/f5YM9kjAQIOuTV-kJEDu9g/zh-cn_image_0000002793039756.png) 
 
 | lime  | #00ff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/7ShwHuVmTAKLbcc6hDSvWQ/zh-cn_image_0000002792879782.png) 
 
 | limegreen  | #32cd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/z6KQsIjxSi2WpzeI3nW0wQ/zh-cn_image_0000002821839689.png) 
 
 | linen  | #faf0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/8EkqdNVbSKCrP8m-8bTYpQ/zh-cn_image_0000002821759689.png) 
 
 | magenta  | #ff00ff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/PoBQzJbLRsulDYP-tvJPbg/zh-cn_image_0000002793039758.png) 
 
 | maroon  | #800000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/DxK5thyrTDSEss-ZJlRfhQ/zh-cn_image_0000002792879784.png) 
 
 | mediumaquamarine  | #66cdaa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/xF3nbLTqRy-0eSeAou9TVQ/zh-cn_image_0000002821839691.png) 
 
 | mediumblue  | #0000cd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/IKlUdToQQEW-YTkci636Aw/zh-cn_image_0000002821759691.png) 
 
 | mediumorchid  | #ba55d3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/yaRzXGzWS8eokKTzAQRZuA/zh-cn_image_0000002793039760.png) 
 
 | mediumpurple  | #9370db  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/lIkH9x7PRBSwj3Xg920ntg/zh-cn_image_0000002792879786.png) 
 
 | mediumseagreen  | #3cb371  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/fVREUYkKQ6qZKpmopNxTbw/zh-cn_image_0000002821839693.png) 
 
 | mediumslateblue  | #7b68ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/gLrY56U8QqaY8PjhjNPVZA/zh-cn_image_0000002821759693.png) 
 
 | mediumspringgreen  | #00fa9a  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/EkQozKCVTE-HQwt-oqu57w/zh-cn_image_0000002793039762.png) 
 
 | mediumturquoise  | #48d1cc  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/MLdoTjSPSaOgGzObATB86Q/zh-cn_image_0000002792879788.png) 
 
 | mediumvioletred  | #c71585  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/PCbdl6V8QQGG3DOq7-9DWw/zh-cn_image_0000002821839695.png) 
 
 | midnightblue  | #191970  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/iRT-2p-NTvijgzhNDGElCQ/zh-cn_image_0000002821759695.png) 
 
 | mintcream  | #f5fffa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/1AA6FCZnRyuuKDOq8CBjxQ/zh-cn_image_0000002793039764.png) 
 
 | mistyrose  | #ffe4e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/nd1BU7laQdmSYt6yw-xiBg/zh-cn_image_0000002792879790.png) 
 
 | moccasin  | #ffe4b5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/st1Tfi1cQb6sj1UY9L0HuA/zh-cn_image_0000002821839697.png) 
 
 | navajowhite  | #ffdead  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/3Dm8GXBkTdyRvOQLi8GZ0w/zh-cn_image_0000002821759697.png) 
 
 | navy  | #000080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/zeAsnewCTVWBz7c-dx3Z2Q/zh-cn_image_0000002793039766.png) 
 
 | oldlace  | #fdf5e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/GBircMuTQqu4QaVyrtFGxA/zh-cn_image_0000002792879792.png) 
 
 | olive  | #808000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/PLjZakzlROyBs3BEljqf3A/zh-cn_image_0000002821839699.png) 
 
 | olivedrab  | #6b8e23  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/uaabyqwHSuK3f2FFIKHjmg/zh-cn_image_0000002821759699.png) 
 
 | orange  | #ffa500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/GHY9TutdSKKgITy3n-Mg8Q/zh-cn_image_0000002793039768.png) 
 
 | orangered  | #ff4500  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/8IRpny8qQRac95XtdLI1mw/zh-cn_image_0000002792879794.png) 
 
 | orchid  | #da70d6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/GnjM-AogR3WH5WkVU6LxDw/zh-cn_image_0000002821839701.png) 
 
 | palegoldenrod  | #eee8aa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/cgQtXbE5S0CdEJ0T0Wjn9g/zh-cn_image_0000002821759701.png) 
 
 | palegreen  | #98fb98  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/NySGRAcaSYKsoelzGRnHeg/zh-cn_image_0000002793039770.png) 
 
 | paleturquoise  | #afeeee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/vlC-R7u1So6PIr59MCSbAQ/zh-cn_image_0000002792879796.png) 
 
 | palevioletred  | #db7093  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/Hp14hJ4YSPi2IN8yOKF8Sw/zh-cn_image_0000002821839703.png) 
 
 | papayawhip  | #ffefd5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/tSiA7h6CTACZhULwK7cHeA/zh-cn_image_0000002821759703.png) 
 
 | peachpuff  | #ffdab9  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/qhL-RDxEQN2Hi_nPpZIeaQ/zh-cn_image_0000002793039772.png) 
 
 | peru  | #cd853f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/Hp6sdGrtTpq2yDjMjmC5Pg/zh-cn_image_0000002792879798.png) 
 
 | pink  | #ffc0cb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/s1KcydtNSQaIwO4h3CerPg/zh-cn_image_0000002821839705.png) 
 
 | plum  | #dda0dd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/FIEABkjqQRShLkR91XcNUw/zh-cn_image_0000002821759705.png) 
 
 | powderblue  | #b0e0e6  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/VZdRSZ1nRZuEMXnIUiKtXg/zh-cn_image_0000002793039774.png) 
 
 | purple  | #800080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/lq3Ux1UKRXuTw3J_c2iAxg/zh-cn_image_0000002792879800.png) 
 
 | rebeccapurple  | #663399  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/CmXs__9VSZaW5fHksrvukg/zh-cn_image_0000002821839707.png) 
 
 | red  | #ff0000  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/W0f66qgXR_SR7K0VeQVviA/zh-cn_image_0000002821759707.png) 
 
 | rosybrown  | #bc8f8f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/s94hXVhZSquOcu4IN2zLlg/zh-cn_image_0000002793039776.png) 
 
 | royalblue  | #4169e1  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/J9f-cTz7TEKA54MD8u4VfA/zh-cn_image_0000002792879802.png) 
 
 | saddlebrown  | #8b4513  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/wYbfkutZQL-iNoymBat2ug/zh-cn_image_0000002821839709.png) 
 
 | salmon  | #fa8072  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/FYSyUZMATnOJqTLNWOywAQ/zh-cn_image_0000002821759709.png) 
 
 | sandybrown  | #f4a460  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/rJCcJtfJRCCeU-daKVfCIg/zh-cn_image_0000002793039778.png) 
 
 | seagreen  | #2e8b57  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/t68hAWOpR76XdkGB8BdFFw/zh-cn_image_0000002792879804.png) 
 
 | seashell  | #fff5ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/kTn-5viYTIGZjMFbWK_IDA/zh-cn_image_0000002821839711.png) 
 
 | sienna  | #a0522d  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/6q0R8MclRv-wMpT6CgrWrA/zh-cn_image_0000002821759711.png) 
 
 | silver  | #c0c0c0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/71tOL-5kSPSf9RVitaFNRw/zh-cn_image_0000002793039780.png) 
 
 | skyblue  | #87ceeb  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/M6xTeeGUSQGrggkE7vmvaA/zh-cn_image_0000002792879806.png) 
 
 | slateblue  | #6a5acd  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/pCX512T4SQyNWVvZgwQAZw/zh-cn_image_0000002821839713.png) 
 
 | slategray  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/6DA3NqQIT3-8eD8Zt-f-6A/zh-cn_image_0000002821759713.png) 
 
 | slategrey  | #708090  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/WlGaQx8OTUqImONXsf3nyg/zh-cn_image_0000002821759713.png) 
 
 | snow  | #fffafa  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/HShREVtcS8GsiBqxKZWVjg/zh-cn_image_0000002793039782.png) 
 
 | springgreen  | #00ff7f  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/nr6yUWX_QCOu5-6NFHSy4Q/zh-cn_image_0000002792879808.png) 
 
 | steelblue  | #4682b4  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/jPIobWMERmGbHw-v_VewGA/zh-cn_image_0000002821839715.png) 
 
 | tan  | #d2b48c  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/J4mwCrKHSeWkcz2P1H_L7w/zh-cn_image_0000002821759715.png) 
 
 | teal  | #008080  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/u-s62pzAQ8-edfR5Y_HXiA/zh-cn_image_0000002793039784.png) 
 
 | thistle  | #d8bfd8  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/oH5q9WvVTQmDs--4FiPsBg/zh-cn_image_0000002792879810.png) 
 
 | tomato  | #ff6347  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/YXzhEOqaQGeqRN_sw9T8YA/zh-cn_image_0000002821839717.png) 
 
 | turquoise  | #40e0d0  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/xNVTUz8iTTmBkllRUrl4ig/zh-cn_image_0000002821759717.png) 
 
 | violet  | #ee82ee  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/I6jMZlnGSy6G_RfsEfJM1w/zh-cn_image_0000002793039786.png) 
 
 | wheat  | #f5deb3  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/u0BaPZc7QseokSi1ru0B-Q/zh-cn_image_0000002792879814.png) 
 
 | white  | #ffffff  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/ko4YdsXIRhGhm4BhBRL9AA/zh-cn_image_0000002821839719.png) 
 
 | whitesmoke  | #f5f5f5  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/JH38VO3BQmOF-s1f2Nbc_A/zh-cn_image_0000002821759719.png) 
 
 | yellow  | #ffff00  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/XKpfO97KTPqYpyywUi6TUA/zh-cn_image_0000002793039788.png) 
 
 | yellowgreen  | #9acd32  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/WBAlz8d_Qqi9ODVHQYJDLQ/zh-cn_image_0000002792879816.png)
