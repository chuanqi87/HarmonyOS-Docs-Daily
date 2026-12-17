[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-component-layout)

[]()[]()  
# 组件布局场景
 

[]()[]()
#### 概述

 
HarmonyOS的ArkUI框架基于声明式UI范式，提供了一套响应式组件体系。该体系通过断点机制与组件的属性绑定对应关系，使开发者能够为不同窗口尺寸区间预定义差异化的布局参数（如columns/span）和样式表现（如字体大小/边距）。当检测到窗口尺寸跨越断点时，触发组件实例的布局重计算和样式切换，实现从手机竖屏到横屏、折叠屏折叠状态切换以及窗口分屏等场景布局转换的实时适配，实现“一次开发，多端部署”的全景体验。
 
ArkUI框架常用的响应式组件及能够实现的布局场景的对应关系如下表：
  


 | 
响应式组件
   | 
布局场景
   | 
响应式布局方式
  
  
 | 
List
   | 
重复列表
   | 
重复布局
  
 
 | 
WaterFlow
   | 
重复瀑布流
  
 
 | 
Swiper
   | 
重复轮播视图
  
 
 | 
Grid
   | 
重复网格
  
 
 | 
SideBarContainer
   | 
侧边栏
   | 
分栏布局
  
 
 | 
Navigation
   | 
单/双栏
  
 
 | 
Navigation+SideBarContainer
   | 
三分栏
  
 
 | 
Tabs
   | 
底部/侧边导航
   | 
挪移布局
  
 
 | 
GridRow/GridCol
   | 
插图和文字组合
  
 
 | 
单列列表
   | 
缩进布局
  
  
 
 
下文将介绍响应式组件如何在一多适配体系中动态调整属性，以适应不同的显示需求。本文仅介绍响应式组件中常用的属性。
 
[]()[]()
#### List
 


 | 
属性
   | 
说明
  
  
 | 
[lanes](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list#lanes9)
   | 
设置不同断点对应List组件布局的列数或行数，及列间距。
  
  
 
 
重复列表布局效果如下图，实现方案和示例代码请参考[列表布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section122004555383)。
  


 | 
横向断点
   | 
sm
   | 
md
   | 
lg
  
  
 | 
布局效果
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/a2PUYDHKTrmvgENaqTc_AQ/zh-cn_image_0000002321147982.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/DRNOzNloSeqdx_pFcKOp3A/zh-cn_image_0000002355266521.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/LeImYpLQSVqjJX8Ph-XWGw/zh-cn_image_0000002321307802.png)
  
  
 
 
 
[]()[]()
#### WaterFlow
 


 | 
属性
   | 
说明
  
  
 | 
[WaterFlowLayoutMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow#waterflowlayoutmode12枚举说明)
   | 
优先考虑视窗内布局信息或涉及动态切换列数时，建议使用SLIDING_WINDOW模式，详情请参考[动态切换列数](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-layout-development-create-waterflow#动态切换列数)。
  
 
 | 
[columnsTemplate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow#columnstemplate)
   | 
设置不同断点下瀑布流布局的列数。
  
 
 | 
[columnsGap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow#columnsgap)
   | 
设置不同断点下列间距。
  
 
 | 
[itemConstraintSize](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow#itemconstraintsize)
   | 
设置不同断点下WaterFlow所有子组件的约束尺寸。
  
  
 
 
重复瀑布流布局效果如下图，实现方案和示例代码请参考[瀑布流布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section4502451713)。
  


 | 
横向断点
   | 
sm
   | 
md
   | 
lg
  
  
 | 
展示布局
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/Qi9BuNFdTi-09qSRc4a4YA/zh-cn_image_0000002355146665.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/0KobfpAhRceyenP34-cT1A/zh-cn_image_0000002321147986.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/kFW0oLH8QH-Z4cYVGxc9qg/zh-cn_image_0000002355266525.png)
  
  
 
 
 
[]()[]()
#### Swiper
 


 | 
属性
   | 
说明
  
  
 | 
[index](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#index)
   | 
设置不同断点下默认展示的子组件索引值。
  
 
 | 
[indicator](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#indicator)
   | 
设置不同断点下是否显示导航点指示器和不同样式。
  
 
 | 
[displayCount](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#displaycount8)
   | 
设置不同断点下Swiper视窗内元素显示的个数。
  
 
 | 
[nextMargin](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#nextmargin10)
   | 
设置不同断点下的后边距，用于露出后一项的一小部分。
  
 
 | 
[prevMargin](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#prevmargin10)
   | 
设置不同断点下的前边距，用于露出前一项的一小部分。
  
 
 | 
[onChange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#onchange)
   | 
根据不同断点，设置索引值。例如lg横向断点下展示3张图片，即当displayCount=3时，当前显示索引为index的图片组（包含index, index+1, index+2），此时返回最右侧索引应为index+2。
  
  
 
 
重复轮播布局效果如下图，实现方案和示例代码请参考[轮播布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section17659141914012)。
  


 | 
横向断点
   | 
sm
   | 
md
   | 
lg
  
  
 | 
展示布局
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/JQJQxbamR4eT0w-_ax18Ow/zh-cn_image_0000002321307814.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/OYG1-n9nQCCIDPeyLvtLxw/zh-cn_image_0000002355146681.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/qm0-xqUOR2ePWUFyzbom5A/zh-cn_image_0000002321147998.png)
  
  
 
 
 
[]()[]()
#### Grid
 


 | 
属性
   | 
说明
  
  
 | 
[columnsTemplate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid#columnstemplate)
   | 
设置不同断点下网格布局列的数量。
  
 
 | 
[rowsTemplate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid#rowstemplate)
   | 
设置不同断点下网格布局行的数量。
  
 
 | 
[columnsGap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid#columnsgap)
   | 
设置不同断点下的列间距。
  
 
 | 
[rowsGap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid#rowsgap)
   | 
设置不同断点下的行间距。
  
  
 
 
重复网格布局效果如下图，实现方案和示例代码请参考[网格布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section1373617413916)。
  


 | 
横向断点
   | 
sm
   | 
md
   | 
lg
  
  
 | 
展示布局
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/jvB3WQkoSF-3vmI3ovg4Dw/zh-cn_image_0000002355266549.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/57Si4eGWT56Are0s73aXrg/zh-cn_image_0000002321307858.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/FNqZIDRtRIGd6NmmpWSkiQ/zh-cn_image_0000002355146725.png)
  
  
 
 
 
[]()[]()
#### SideBarContainer
 


 | 
属性
   | 
说明
  
  
 | 
[showSideBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar)
   | 
设置不同断点下侧边栏是否默认显示。
  
 
 | 
[SideBarContainerType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#sidebarcontainertype枚举说明)
   | 
设置不同断点下容器内侧边栏样式。
  
 
 | 
[sideBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#sidebarwidth)
   | 
设置不同断点下侧边栏的宽度。
  
 
 | 
[minSideBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#minsidebarwidth)
   | 
设置不同断点下侧边栏最小宽度。
  
 
 | 
[maxSideBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#maxsidebarwidth)
   | 
设置不同断点下侧边栏最大宽度。
  
  
 
 
侧边栏布局效果如下图，实现方案和示例代码请参考[侧边栏](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section10393142415418)。
  


 | 
横向断点
   | 
sm
   | 
md
   | 
lg
  
  
 | 
展示布局
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/SUnYuwZbSDCFaSc05CnkSw/zh-cn_image_0000002321148054.png)![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/Qe90m89QQKiZtA9_-JuWBg/zh-cn_image_0000002355266589.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/Nw96YHFbQ6WdtQBvnTl33A/zh-cn_image_0000002321307870.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/DkXwqHzBRy2glWvh15STIA/zh-cn_image_0000002355146741.png)
  
  
 
 
 
[]()[]()
#### Navigation
 


 | 
属性
   | 
说明
  
  
 | 
[mode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#mode9)
   | 
设置不同断点下导航栏的显示模式：单栏或双栏。
  
 
 | 
[navBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#navbarwidth9)
   | 
设置不同断点下导航栏的宽度。
  
  
 
 
单/双栏布局效果如下图，实现方案和示例代码请参考[单/双栏](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section631723412132)。
  


 | 
横向断点
   | 
sm
   | 
md
   | 
lg
  
  
 | 
布局说明
   | 
导航栏和内容区单栏显示
   | 
导航栏和内容区分栏显示
 
导航栏宽度50%
   | 
导航栏和内容区分栏显示
 
导航栏宽度50%
  
 
 | 
布局效果
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/TKfyynvoS3KCBoi6Y_6DOw/zh-cn_image_0000002321148066.png)![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/S9n3gc9eTOSkwC7DeqqkVQ/zh-cn_image_0000002355266597.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/QEx6kre6RB6s4mN_nFl4Ng/zh-cn_image_0000002321307874.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/gaY1VOj6Tq6iNV9FKjFInw/zh-cn_image_0000002355146753.png)
  
  
 
 
 
[]()[]()
#### SideBarContainer+Navigation
 


 | 
SideBarContainer属性
   | 
说明
  
  
 | 
[showSideBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar)
   | 
设置不同断点下侧边栏是否默认显示。
  
 
 | 
[sideBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#sidebarwidth)
   | 
设置不同断点下侧边栏的宽度。
  
 
 | 
[minSideBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#minsidebarwidth)
   | 
设置不同断点下侧边栏最小宽度。
  
 
 | 
[maxSideBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#maxsidebarwidth)
   | 
设置不同断点下侧边栏最大宽度。
  
  
 
  


 | 
Navigation属性
   | 
说明
  
  
 | 
[mode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#mode9)
   | 
设置不同断点下导航栏的显示模式：单栏或双栏。
  
 
 | 
[navBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#navbarwidth9)
   | 
设置不同断点下导航栏的宽度。
  
  
 
 
三分栏布局效果如下图，实现方案和示例代码请参考[三分栏](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section5436540101314)。
  


 | 
横向断点
   | 
sm
   | 
md
   | 
lg
  
  
 | 
布局效果
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/2spsQ9O4Qg21UOxieHSAfw/zh-cn_image_0000002321148086.png)![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/D-ZI57UoTIyRRk2drmdI3w/zh-cn_image_0000002355266609.png)![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/_eI7qZf_QvKcJd-Vcn32Qg/zh-cn_image_0000002321307890.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/HnmI2vK8Sjqj0CA2iTMg7g/zh-cn_image_0000002355146765.png)![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/8di22aukS4uqKbTZ8MSSTA/zh-cn_image_0000002321148106.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/JQWvIdF5SJ2jT6ZOvgae6A/zh-cn_image_0000002355266625.png)
  
  
 
 
 
[]()[]()
#### Tabs
 


 | 
属性
   | 
说明
  
  
 | 
[vertical](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#vertical)
   | 
设置不同断点下Tabs为横向或纵向。
  
 
 | 
[barPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#tabsoptions15)
   | 
设置不同断点下Tabs的页签位置。
  
 
 | 
[barMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#barmode)
   | 
设置不同断点下TabBar的布局模式，以及Scrollable模式下TabBar的布局样式。
  
 
 | 
[barWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#barwidth)
   | 
设置不同断点下TabBar的宽度。
  
 
 | 
[barHeight](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#barheight)
   | 
设置不同断点下TabBar的高度。
  
  
 
 
底部/侧边导航布局效果如下图，实现方案和示例代码请参考[底部/侧边导航](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section498443175014)。
  


 | 
横向断点
   | 
sm
   | 
md
   | 
lg
  
  
 | 
布局效果
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/RcKQStlJRlC-tka5gEYxpA/zh-cn_image_0000002321307914.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/b09wxtKIS-KMI3VoBM6WNw/zh-cn_image_0000002355146781.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/zlt0-SR4Toi25FUYwNbFHA/zh-cn_image_0000002321148118.png)
  
  
 
 
 
[]()[]()
#### GridRow/GridCol

栅格系统由容器组件GridRow和子组件GridCol组成，通过调整不同的属性可以实现挪移布局和缩进布局。
  


 | 
GridRow属性
   | 
说明
  
  
 | 
[columns](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow#gridrowoptions对象说明)
   | 
设置不同断点下栅格容器划分的布局列数。
  
 
 | 
[breakpoints](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow#gridrowoptions对象说明)
   | 
设置断点的划分阈值与横向断点一致。
  
  
 
  


 | 
GridCol属性
   | 
说明
  
  
 | 
[span](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridcol#gridcoloptions对象说明)
   | 
设置不同断点下栅格子组件的占用列数。
  
 
 | 
[offset](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridcol#gridcoloptions对象说明)
   | 
设置不同断点下栅格子组件的偏移列数。
  
 
 | 
[order](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridcol#gridcoloptions对象说明)
   | 
设置不同断点下栅格子组件的序号。
  
  
 
 
挪移布局
 
插图和文字组合布局效果如下图，实现方案和示例代码请参考[插图和文字组合布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section12847170175118)。
  


 | 
横向断点
   | 
sm
   | 
md
   | 
lg
  
  
 | 
布局效果
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/WP9uzyNjQberaYrvFX2MDA/zh-cn_image_0000002355266629.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/-0xnSwcdQnWU9rnk7r_5iw/zh-cn_image_0000002321307922.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/7T0nkc7RSMmjxpxz7oEo_g/zh-cn_image_0000002355146789.png)
  
  
 
 
缩进布局
 
单列列表布局效果如下图，实现方案和示例代码请参考[缩进布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section74801750591)。
  


 | 
横向断点
   | 
sm
   | 
md
   | 
lg
  
  
 | 
布局效果
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/Qpf35tvERDqrEXsKk88ToQ/zh-cn_image_0000002321148130.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/N6SthDg8SM2ZwUKvHhGumA/zh-cn_image_0000002355266649.png)
   | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/fEdmN9-DQ56pv_2bOhkBOw/zh-cn_image_0000002321307930.png)
  
  
 
 
 
[]()[]()
#### 示例代码

 

- [基于一多能力实现响应式布局](https://gitcode.com/harmonyos_samples/ResponsiveLayout)
