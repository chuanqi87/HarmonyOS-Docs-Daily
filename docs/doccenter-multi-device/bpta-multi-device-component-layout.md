[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-component-layout)

[]()[]()  
# 组件布局场景
 
 
[]()[]()
#### 概述

HarmonyOS的ArkUI框架基于声明式UI范式，提供了一套响应式组件体系。该体系通过断点机制与组件的属性绑定对应关系，使开发者能够为不同窗口尺寸区间预定义差异化的布局参数（如columns/span）和样式表现（如字体大小/边距）。当检测到窗口尺寸跨越断点时，触发组件实例的布局重计算和样式切换，实现从手机竖屏到横屏、折叠屏折叠状态切换以及窗口分屏等场景布局转换的实时适配，实现“一次开发，多端部署”的全景体验。
 
ArkUI框架常用的响应式组件及能够实现的布局场景的对应关系如下表：
  


 | 响应式组件  | 布局场景  | 响应式布局方式 
  
 | List  | 重复列表  | 重复布局 
 
 | WaterFlow  | 重复瀑布流  | 重复布局 
 
 | Swiper  | 重复轮播视图  | 重复布局 
 
 | Grid  | 重复网格  | 重复布局 
 
 | SideBarContainer  | 侧边栏  | 分栏布局 
 
 | Navigation  | 单/双栏  | 分栏布局 
 
 | Navigation+SideBarContainer  | 三分栏  | 分栏布局 
 
 | Tabs  | 底部/侧边导航  | 挪移布局 
 
 | GridRow/GridCol  | 插图和文字组合  | 挪移布局 
 
 | GridRow/GridCol  | 单列列表  | 缩进布局 
  
 
 
下文将介绍响应式组件如何在一多适配体系中动态调整属性，以适应不同的显示需求。本文仅介绍响应式组件中常用的属性。
 
  
[]()[]()
#### List
 


 | 属性  | 说明 
  
 | [lanes](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list#lanes9)  | 设置不同断点对应List组件布局的列数或行数，及列间距。 
  
 
 
重复列表布局效果如下图，实现方案和示例代码请参考[列表布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#列表布局)。
  


 | 横向断点  | sm  | md  | lg 
  
 | 布局效果  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/-cS73LzVTkCI4Hw77LOjcA/zh-cn_image_0000002810651942.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/cddIyaUlTWuzdC7k4XUXeQ/zh-cn_image_0000002838651861.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/t1cdOPZlQVGXykVsOitK4A/zh-cn_image_0000002838771885.png) 
  
 
 
  
[]()[]()
#### WaterFlow
 


 | 属性  | 说明 
  
 | [WaterFlowLayoutMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow#waterflowlayoutmode12枚举说明)  | 优先考虑视窗内布局信息或涉及动态切换列数时，建议使用SLIDING_WINDOW模式，详情请参考[动态切换列数](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-layout-development-create-waterflow#动态切换列数)。 
 
 | [columnsTemplate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow#columnstemplate)  | 设置不同断点下瀑布流布局的列数。 
 
 | [columnsGap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow#columnsgap)  | 设置不同断点下列间距。 
 
 | [itemConstraintSize](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow#itemconstraintsize)  | 设置不同断点下WaterFlow所有子组件的约束尺寸。 
  
 
 
重复瀑布流布局效果如下图，实现方案和示例代码请参考[瀑布流布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#瀑布流布局)。
  


 | 横向断点  | sm  | md  | lg 
  
 | 展示布局  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/6jJmcThcSQev6ZOSm2gKtQ/zh-cn_image_0000002810491952.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/wqL1bvXcRqmGp6uQa6hARA/zh-cn_image_0000002810651944.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/eSji6WYqTkakk-frQdsuAQ/zh-cn_image_0000002838651863.png) 
  
 
 
  
[]()[]()
#### Swiper
 


 | 属性  | 说明 
  
 | [index](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#index)  | 设置不同断点下默认展示的子组件索引值。 
 
 | [indicator](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#indicator)  | 设置不同断点下是否显示导航点指示器和不同样式。 
 
 | [displayCount](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#displaycount8)  | 设置不同断点下Swiper视窗内元素显示的个数。 
 
 | [nextMargin](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#nextmargin10)  | 设置不同断点下的后边距，用于露出后一项的一小部分。 
 
 | [prevMargin](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#prevmargin10)  | 设置不同断点下的前边距，用于露出前一项的一小部分。 
 
 | [onChange](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper#onchange)  | 根据不同断点，设置索引值。例如lg横向断点下展示3张图片，即当displayCount=3时，当前显示索引为index的图片组（包含index, index+1, index+2），此时返回最右侧索引应为index+2。 
  
 
 
重复轮播布局效果如下图，实现方案和示例代码请参考[轮播布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#轮播布局)。
  


 | 横向断点  | sm  | md  | lg 
  
 | 展示布局  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/q76uPcauTXGd4uttRA3MpA/zh-cn_image_0000002838771887.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/PdpGvPugT2O6zCUl0_G8oA/zh-cn_image_0000002810491954.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/8IdfcRpsQb2Ju28YAUHQRw/zh-cn_image_0000002810651946.png) 
  
 
 
  
[]()[]()
#### Grid
 


 | 属性  | 说明 
  
 | [columnsTemplate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid#columnstemplate)  | 设置不同断点下网格布局列的数量。 
 
 | [rowsTemplate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid#rowstemplate)  | 设置不同断点下网格布局行的数量。 
 
 | [columnsGap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid#columnsgap)  | 设置不同断点下的列间距。 
 
 | [rowsGap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid#rowsgap)  | 设置不同断点下的行间距。 
  
 
 
重复网格布局效果如下图，实现方案和示例代码请参考[网格布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#网格布局)。
  


 | 横向断点  | sm  | md  | lg 
  
 | 展示布局  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/JyynlfpwR6up1TSyD295OQ/zh-cn_image_0000002838651865.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/P4ApRvXXTuK154ZB0sRQsQ/zh-cn_image_0000002838771889.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/8ao6zeTbQPSEaFTC5qzpkw/zh-cn_image_0000002810491956.png) 
  
 
 
  
[]()[]()
#### SideBarContainer
 


 | 属性  | 说明 
  
 | [showSideBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar)  | 设置不同断点下侧边栏是否默认显示。 
 
 | [SideBarContainerType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#sidebarcontainertype枚举说明)  | 设置不同断点下容器内侧边栏样式。 
 
 | [sideBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#sidebarwidth)  | 设置不同断点下侧边栏的宽度。 
 
 | [minSideBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#minsidebarwidth)  | 设置不同断点下侧边栏最小宽度。 
 
 | [maxSideBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#maxsidebarwidth)  | 设置不同断点下侧边栏最大宽度。 
  
 
 
侧边栏布局效果如下图，实现方案和示例代码请参考[侧边栏](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#侧边栏)。
  


 | 横向断点  | sm  | md  | lg 
  
 | 展示布局  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/WClv4nXsTsCypgAX9V0Swg/zh-cn_image_0000002810651948.png)![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/6QcIJFMCQy6Md5OYIa07CA/zh-cn_image_0000002838651867.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/KJw0TrkgTNGgmoUb1ism8A/zh-cn_image_0000002838771891.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/_Gx6vcQsTQSbD-BcF30Q9g/zh-cn_image_0000002810491958.png) 
  
 
 
  
[]()[]()
#### Navigation
 


 | 属性  | 说明 
  
 | [mode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#mode9)  | 设置不同断点下导航栏的显示模式：单栏或双栏。 
 
 | [navBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#navbarwidth9)  | 设置不同断点下导航栏的宽度。 
  
 
 
单/双栏布局效果如下图，实现方案和示例代码请参考[单栏与双栏](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section631723412132)。
  


 | 横向断点  | sm  | md  | lg 
  
 | 布局说明  | 导航栏和内容区单栏显示  | 
导航栏和内容区分栏显示
 
导航栏宽度50%
   | 
导航栏和内容区分栏显示
 
导航栏宽度50%
  
 
 | 布局效果  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/yUqtqS3WQhe9r2GHvVpTFA/zh-cn_image_0000002810651950.png)![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/rT4NmdHuSbOVehDkc6AfnA/zh-cn_image_0000002838651869.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/LbpJcTkvTRGgHjMZhn_vmg/zh-cn_image_0000002838771893.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/UIR8ZbqjTsuDYUry61MVHA/zh-cn_image_0000002810491960.png) 
  
 
 
  
[]()[]()
#### SideBarContainer+Navigation
 


 | SideBarContainer属性  | 说明 
  
 | [showSideBar](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#showsidebar)  | 设置不同断点下侧边栏是否默认显示。 
 
 | [sideBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#sidebarwidth)  | 设置不同断点下侧边栏的宽度。 
 
 | [minSideBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#minsidebarwidth)  | 设置不同断点下侧边栏最小宽度。 
 
 | [maxSideBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer#maxsidebarwidth)  | 设置不同断点下侧边栏最大宽度。 
  
 
  


 | Navigation属性  | 说明 
  
 | [mode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#mode9)  | 设置不同断点下导航栏的显示模式：单栏或双栏。 
 
 | [navBarWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#navbarwidth9)  | 设置不同断点下导航栏的宽度。 
  
 
 
三分栏布局效果如下图，实现方案和示例代码请参考[三分栏](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section5436540101314)。
  


 | 横向断点  | sm  | md  | lg 
  
 | 布局效果  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/CgJngDy-TnqXIjHBFCGwog/zh-cn_image_0000002810651952.png)![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/SDm2Qq8mR-ibWnxdcCy8rg/zh-cn_image_0000002838651871.png)![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/dRlHgi1bR0e4sgA2oFnm-Q/zh-cn_image_0000002838771895.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/MlSfU9OEQtiED3U0fXugGg/zh-cn_image_0000002810491962.png)![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/RYgqst-iTv6Ez0sr6wGYLg/zh-cn_image_0000002810651954.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/JiSVjGjGSeGlY511_zdEqA/zh-cn_image_0000002838651873.png) 
  
 
 
  
[]()[]()
#### Tabs
 


 | 属性  | 说明 
  
 | [vertical](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#vertical)  | 设置不同断点下Tabs为横向或纵向。 
 
 | [barPosition](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#barposition9)  | 设置不同断点下Tabs的页签位置。 
 
 | [barMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#barmode)  | 设置不同断点下TabBar的布局模式，以及Scrollable模式下TabBar的布局样式。 
 
 | [barWidth](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#barwidth)  | 设置不同断点下TabBar的宽度。 
 
 | [barHeight](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs#barheight)  | 设置不同断点下TabBar的高度。 
  
 
 
底部/侧边导航布局效果如下图，实现方案和示例代码请参考[底部与侧边导航](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#section498443175014)。
  


 | 横向断点  | sm  | md  | lg 
  
 | 布局效果  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/QOHfCwEPTUmqbTQm6SHYsg/zh-cn_image_0000002838771897.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/SZd_oxzSSUqKQMItBCV0XA/zh-cn_image_0000002810491964.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/ye3u46ZGTM6RWe76vlNnYQ/zh-cn_image_0000002810651956.png) 
  
 
 
  
[]()[]()
#### GridRow/GridCol

栅格系统由容器组件GridRow和子组件GridCol组成，通过调整不同的属性可以实现挪移布局和缩进布局。
  


 | GridRow属性  | 说明 
  
 | [GridRowOptions对象说明](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow#gridrowoptions对象说明)的columns  | 设置不同断点下栅格容器划分的布局列数。 
 
 | [GridRowOptions对象说明](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow#gridrowoptions对象说明)的breakpoints  | 设置断点的划分阈值与横向断点一致。 
  
 
  


 | GridCol属性  | 说明 
  
 | [GridColOptions对象说明](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridcol#gridcoloptions对象说明)的span  | 设置不同断点下栅格子组件的占用列数。 
 
 | [GridColOptions对象说明](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridcol#gridcoloptions对象说明)的offset  | 设置不同断点下栅格子组件的偏移列数。 
 
 | [GridColOptions对象说明](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridcol#gridcoloptions对象说明)的order  | 设置不同断点下栅格子组件的序号。 
  
 
 
挪移布局
 
插图和文字组合布局效果如下图，实现方案和示例代码请参考[插图和文字组合布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#插图和文字组合布局)。
  


 | 横向断点  | sm  | md  | lg 
  
 | 布局效果  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/3Wj66V-8Qyi3oQMCcKfVJA/zh-cn_image_0000002838651875.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/mbfWJcAySiyrRDZYikKuhA/zh-cn_image_0000002838771899.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/WF2bvr-xQtCBlyWYEDjwwg/zh-cn_image_0000002810491966.png) 
  
 
 
缩进布局
 
单列列表布局效果如下图，实现方案和示例代码请参考[缩进布局](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-page-layout#缩进布局)。
  


 | 横向断点  | sm  | md  | lg 
  
 | 布局效果  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/PWLs_ISWQrmjUNUS3sKCaQ/zh-cn_image_0000002810651958.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/tzRvTTwLR16DArrktOexpA/zh-cn_image_0000002838651877.png)  | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/7PZWa3H7RkafVHpc5tFChA/zh-cn_image_0000002838771901.png) 
  
 
 
  
[]()[]()
#### 示例代码


- [基于一多能力实现响应式布局](https://gitcode.com/harmonyos_samples/ResponsiveLayout)
