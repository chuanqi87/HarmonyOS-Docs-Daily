[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-style)

[]()[]()   
# 显示自定义地图
   
    
     []()[]()     
#### 场景介绍
     
本章节将向您介绍如何在应用中添加自定义样式的地图。
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/4R6tVMe_QS2ANPpiMQM14Q/zh-cn_image_0000002843858867.jpg)
    
    
     []()[]()     
#### 接口说明
     
自定义样式功能主要由[CustomMapStyleOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#custommapstyleoptions)、[setCustomMapStyle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#setcustommapstyle)提供，更多接口及使用方法请参见[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#setcustommapstyle)。
     
      
               
          | 接口名          | 描述        
                      
          | [CustomMapStyleOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#custommapstyleoptions)          | 自定义样式参数。        
        
          | [setCustomMapStyle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-map-mapcomponentcontroller#setcustommapstyle)(customMapStyleOptions: [mapCommon.CustomMapStyleOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/map-common#custommapstyleoptions)): Promise<void>          | 将地图样式修改为自定义样式。        
             
     
    
    
     []()[]()     
#### 开发步骤
     
Map Kit提供两种方法设置自定义地图样式：
     
      
-        
设置样式ID：使用[Petal Maps Studio](https://developer.petalmaps.com/console/studio/)管理地图样式，并使用样式ID将它们链接到您的地图上。您可以在[Petal Maps Studio](https://developer.petalmaps.com/console/studio/)上创建新样式，或导入现有样式定义。样式一旦发布，使用此样式的应用都会自动应用新样式。
      
      
-        
设置样式内容：通过传入自定义JSON更改地图样式，JSON的定义参见[样式参考](#样式参考)。
      
     
    
    
     []()[]()     
#### [h2]设置样式ID
     
      
-        
导入相关模块。
       
```typescript
import { MapComponent, mapCommon, map } from '@kit.MapKit';
import { AsyncCallback, BusinessError } from '@kit.BasicServicesKit';
```
      
      
-        
创建样式ID。
       
a.登录[Petal Maps Studio](https://developer.petalmaps.com/console/studio/)。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/zc5PRsj3RImRpinVJmoqdA/zh-cn_image_0000002843778887.png)
       
b.点击“Create map”创建自定义样式。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/0-RV3tbbTHyaRPM4vxD9_Q/zh-cn_image_0000002815739096.png)
       
c.导入JSON样式文件，点击“Import”。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/1ddOiDbtQWeIyEhpTZI_ZA/zh-cn_image_0000002815579126.png)
       
d.在编辑器里修改样式。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/4v046oGKQemqQe-wI4BxIQ/zh-cn_image_0000002843858869.png)
       
e.点击“SAVE”生成预览ID，预览ID在编辑样式时会重新生成，您可以通过预览ID测试样式效果。点击“PUBLISH”发布生成样式ID，样式ID是唯一ID，一旦发布生效不会变化。
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/8rMsNBsfTqu4zcDrYF0fGA/zh-cn_image_0000002843778889.png)
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/p0aGRviCS_qLgrTvzcmDDg/zh-cn_image_0000002815739098.png)
      
      
-        
Map Kit提供两种方法设置样式ID：
       
        
-          
在创建地图后设置样式ID
         
```TypeScript
@Entry
@Component
struct MapStyleDemo {
  // ...
  private TAG = 'MapStyleDemo';
  private mapOptions?: mapCommon.MapOptions;
  private mapController?: map.MapComponentController;
  private callback?: AsyncCallback<map.MapComponentController>;

  aboutToAppear(): void {
    // 地图初始化参数
    this.mapOptions = {
      position: {
        target: {
          latitude: 31.984410259206815,
          longitude: 118.76625379397866
        },
        zoom: 15
      }
    };
    this.callback = async (err, mapController) => {
      if (!err) {
        this.mapController = mapController;
        // 自定义样式参数，styleId需要替换为您自己的样式ID或者预览ID，样式ID或者预览ID可在Petal Maps Studio平台上创建
        let param: mapCommon.CustomMapStyleOptions = {
          styleId: 'XXX'
        };
        // 设置自定义样式
        try {
          await this.mapController.setCustomMapStyle(param);
          console.info(this.TAG + `setCustomMapStyle OK`);
        } catch (error) {
          console.error(this.TAG + `Failed to set CustomMapStyle, code is：${error.code}, message is
          ${error.message}`);
        }
      } else {
        console.error(`Failed to initialize the map, code is：${err.code}, message is ${err.message}`);
      }
    };
  }

  build() {
    // ...
      Stack() {
        // 调用MapComponent组件初始化地图
        Column() {
          MapComponent({ mapOptions: this.mapOptions, mapCallback: this.callback });
        }.width('100%')
      }.height('100%')
    // ...
  }
}
```
        
        
-          
在初始化地图时设置样式ID
         
```TypeScript
@Entry
@Component
struct MapStyleDemo {
  // ...
  private TAG = 'MapStyleDemo';
  private mapOptions?: mapCommon.MapOptions;
  private mapController?: map.MapComponentController;
  private callback?: AsyncCallback<map.MapComponentController>;

  aboutToAppear(): void {
    // 地图初始化参数
    this.mapOptions = {
      position: {
        target: {
          latitude: 31.984410259206815,
          longitude: 118.76625379397866
        },
        zoom: 15
      }
    };
    this.callback = async (err, mapController) => {
      if (!err) {
        this.mapController = mapController;
        // 自定义样式参数，styleId需要替换为您自己的样式ID或者预览ID，样式ID或者预览ID可在Petal Maps Studio平台上创建
        let param: mapCommon.CustomMapStyleOptions = {
          styleId: 'XXX'
        };
        // 设置自定义样式
        try {
          await this.mapController.setCustomMapStyle(param);
          console.info(this.TAG + `setCustomMapStyle OK`);
        } catch (error) {
          console.error(this.TAG + `Failed to set CustomMapStyle, code is：${error.code}, message is
          ${error.message}`);
        }
      } else {
        console.error(`Failed to initialize the map, code is：${err.code}, message is ${err.message}`);
      }
    };
  }

  build() {
    // ...
      Stack() {
        // 调用MapComponent组件初始化地图
        Column() {
          MapComponent({ mapOptions: this.mapOptions, mapCallback: this.callback });
        }.width('100%')
      }.height('100%')

      // ...
  }
}
```
         
设置样式ID之后效果如下：
         
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/-G-dcH_MSTaBaXtbbowSzg/zh-cn_image_0000002815579128.jpg)
        
       
      
     
    
    
     []()[]()     
#### [h2]设置样式内容
     
      
-        
导入相关模块。
       
```typescript
import { MapComponent, mapCommon, map } from '@kit.MapKit';
import { AsyncCallback } from '@kit.BasicServicesKit';
```
      
      
-        
设置样式内容。
       
```TypeScript
@Entry
@Component
struct MapStyleDemo {
  // ...
  private mapOptions?: mapCommon.MapOptions;
  private mapController?: map.MapComponentController;
  private callback?: AsyncCallback<map.MapComponentController>;

  aboutToAppear(): void {
    // 地图初始化参数
    this.mapOptions = {
      position: {
        target: {
          latitude: 31.984410259206815,
          longitude: 118.76625379397866
        },
        zoom: 15
      }
    };
    this.callback = async (err, mapController) => {
      if (!err) {
        this.mapController = mapController;
        // 自定义样式参数
        let param: mapCommon.CustomMapStyleOptions = {
          styleContent: `[{
                   'mapFeature': 'landcover.natural',
                   'options': 'geometry.fill',
                   'paint': {
                       'color': '#8FBC8F'
                   }},
                   {
                  'mapFeature': 'water',
                  'options': 'geometry.fill',
                  'paint': {
                      'color': '#4682B4'
                  }}]`
        };
        // 设置自定义样式
        await this.mapController.setCustomMapStyle(param);
      } else {
        console.error(`Failed to initialize the map, code is：${err.code}, message is ${err.message}`);
      }
    };
  }

  build() {
    // ...
      Stack() {
        // 调用MapComponent组件初始化地图
        Column() {
          MapComponent({ mapOptions: this.mapOptions, mapCallback: this.callback });
        }.width('100%')
      }.height('100%')

      // ...
  }
}
```
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/-EvoSxoOTBWcDYRK3gKZQA/zh-cn_image_0000002843858871.jpg)
      
     
    
    
     []()[]()     
#### [h2]样式参考
     
自定义地图样式JSON内容通过下列4个元素来定义地图样式：
     
      
-        
mapFeature：地图要素
      
      
-        
options：元素选项
       
        
- geometry.fill：几何填充
        
- geometry.stroke：几何描边
        
- geometry.icon：几何图标
        
- labels.text.fill：文本填充
        
- labels.text.stroke：文本描边
       
      
      
-        
paint：绘制属性
       
        
- color：颜色，16进制颜色，例如“#FFFF00”
        
- weight：线条宽度。整型值，[1, 24]，默认为1，大于1表示加宽
        
- icon-type：图标类型，目前支持night、simple、standard
       
      
      
-        
visibility：可见属性，默认为可见
       
        
- true：可见
        
- false：不可见
       
      
     
     
下列各表将向您展示支持修改的地图元素。
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/-gJHCQlKSLyQSWqk90Kgog/note_3.0-zh-cn.png)       
       
        
- 图标类型icon-type支持范围为：standard/night/simple。
       
      
     
     
      
-        
All
       
All代表全部，即所有类别的集合，支持能力范围同其他所有列表，All仅可调整visibility（可见属性）。
      
      
-        
Administrative
       
        
                   
            |             
元素类型
            
Feature type
                       |             
填充颜色
            
Geometry.
            
fill.
            
color
                       |             
填充宽度
            
Geometry.
            
fill.
            
weight
                       |             
描边颜色
            
Geometry.
            
stroke.
            
color
                       |             
描边宽度
            
Geometry.
            
stroke.
            
weight
                       |             
填充颜色
            
Labels.
            
fill.
            
color
                       |             
文本大小
            
Labels.
            
fill.
            
weight
                       |             
描边颜色
            
Labels.
            
stroke.
            
color
                       |             
描边大小
            
Labels.
            
stroke.
            
weight
                       |             
图标类型
            
Icon.
            
icon-type
                     
                            
            |             
Capital
            
首都
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/-DNZBFUwRNmjr43am42gTw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/GUi2b3p5SHG-PO4bVUh77A/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/5fzm85uhTly8q5aZXNLeyQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/duZ5F6s1TeeT3XJeGOSPcg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/nOUNznqOQ6yMRZkYu1MiFQ/zh-cn_image_0000002843778891.png)          
          
            |             
Country
            
国家
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/6innV9OVRsWT2jnuXaCdGQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/BAREHk5ZTwisPf96gqqhrw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/CYLGsHC9SkesKojV2XoFvg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/yWb8K6eNReOrBy9Ki_scDA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/6lwV6sPWQbOV83gS_Yx8bA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/w1_QFPTIRXi_imDkGaI7og/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/PbObUMpqSqyyTXJru1d0EA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/4PjOvHL7S0itQ_rM5VjfXA/zh-cn_image_0000002843778891.png)            | -          
          
            |             
District
            
区/县
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/B74DGExFTF6x0P_QGHyMgQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/nSErXojwSWyRr5J3ABZ37A/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/YVLG3xxyTcqay0bHuZKoyA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/_XvFF0cYQZ-tRJwLkZDblQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/im-KzMKyQCGbfij0g1pgfw/zh-cn_image_0000002843778891.png)          
          
            |             
Locality
            
乡村、城镇
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/dPqDrSdORqCFVCT704JEwQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/lwgUh8IqQ5KwThfYok_hiA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/iXOrTrA6TwSpFjgw9ubkUw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/BkeHA-78SJq0EULNdTDS3w/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/7Od_8BRqQmyjRabpA_VDQQ/zh-cn_image_0000002843778891.png)          
          
            |             
Major-city
            
1-4级城市
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/-KArENQCTuGGHRPoSnAPNg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/cGD7zqfMSsqaiex89lgN4A/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/Dxfiyu_7SJKlEH64rnZijQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/cYMvultXRiOjq0EspYwT5g/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/WXwQkohGTRu3eBWX25zwwg/zh-cn_image_0000002843778891.png)          
          
            |             
Province
            
省
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/--JtDG_vSnejoWSvXBGvmg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/CQv5w7YLRMW_oKv39tJnLg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/DOjBWXF0TZuf6wLhHea0MQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/k0w_JG2WT1GyPLFmSqvVqw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/KINyGhqMQUiRPEhLrM-L4Q/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/czLzKcNfQBuAdVafETNDwQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/aptucyjNQQeWIwIaZu7TIw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/iGKcsytcQOeWBZE_bIq3ng/zh-cn_image_0000002843778891.png)            | -          
                 
       
      
      
-        
Landcover
       
        
                   
            |             
元素类型
            
Feature type
                       |             
填充颜色
            
Geometry.
            
fill.
            
color
                       |             
描边颜色
            
Geometry.
            
stroke.
            
color
                       |             
填充颜色
            
Labels.
            
fill.
            
color
                       |             
文本大小
            
Labels.
            
fill.
            
weight
                       |             
描边颜色
            
Labels.
            
stroke.
            
color
                       |             
描边大小
            
Labels.
            
stroke.
            
weight
                     
                            
            |             
Attraction
            
游乐场、动植物园等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/XpaLLHAuS0OhLp_IaWb9pQ/zh-cn_image_0000002843778891.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/7nImk6G8ToKX7PhZHv6gQw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/0JhdKBBWSWuGLR86fmjY1g/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/TsQCvUXIRlCrTrOC0cAerA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/-Fv1Y-N3SUm-G65WNTdncg/zh-cn_image_0000002843778891.png)          
          
            |             
Business
            
购物中心、商业区等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/rY6lqC3YTsmBgRkE1qvYqg/zh-cn_image_0000002843778891.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/NeZDIEutQOKO0lZv8cWXzA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/8P_xkgTtTnKUoB87mjQjHw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/CYkOT6TMQiWM0BFS6kMP5A/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/UQdpYUmwR7eJNLG4aATIeQ/zh-cn_image_0000002843778891.png)          
          
            |             
College
            
学校
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/i1Dx9-YfS_Wb9CfCTL3-Zw/zh-cn_image_0000002843778891.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/ysL9tYf_QweCoeN6_mIbEw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/JnLsonbUTYGBp1feKyhdRg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/GkcmABnSTUytbQvMEE0kKA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/vVwp9fLARHSjH6z-2x4f8Q/zh-cn_image_0000002843778891.png)          
          
            |             
Hospital
            
医院
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/7_jPFF2qTQ6sP3kpdBe_IA/zh-cn_image_0000002843778891.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/uRxwq5FpRz6mTD45g6PsFg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/1elWCZBoRSKa5IMaJ5IiUQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/hVlEkP2rTXuqeVgkPGoKaw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/ItSqm8AdSVmnjUript8rbw/zh-cn_image_0000002843778891.png)          
          
            |             
Human-made
            
聚集区、小区、工业区、监狱地面等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/XJZkuTeSQo6-4s1KGqByPg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/lOBRLLFnSQ2YPrCJDz0K3g/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/nRuGLT7NS22frrM3LHHPwg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/7MbuuSWrRM-LmHBqWXqj0w/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/CIJICmSATNue02N5mIwl-w/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/2Yfz3947QfugRkfLq8bHiA/zh-cn_image_0000002843778891.png)          
          
            |             
Human-made
            
建筑物
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/HVB2FuW1QQWOdXRf7EYN0Q/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/BbQawfh3RXCF7UOmuft2Rw/zh-cn_image_0000002843778891.png)            | -            | -            | -            | -          
          
            |             
Natural
            
陆地、岛屿、海滩、冰川等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/fUJKwOuRTby4bQNqe_49TA/zh-cn_image_0000002843778891.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/XJWkvCdNS5K76DTeOQ2r6g/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/PUlwb9HxQCS8rpqiivYa0g/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/fnO_ZUbTQ8iSbhuFl1zfEQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/_oKJyJhLTqKGMG_LhgnNZQ/zh-cn_image_0000002843778891.png)          
          
            |             
Parkland
            
森林、公园、荒地、高尔夫球场等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/SS1UOgKjTFG-lObXfuC_kQ/zh-cn_image_0000002843778891.png)            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/rxHrjnAYRuK9dlJHyjZ3pA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/nWuAij1xTtuF_BLQulUOhw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/PM_2uxRwR-OmvabG3_wKbw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/2Ei_CsRVTmGC3vl8YJvqUg/zh-cn_image_0000002843778891.png)          
                 
       
      
      
-        
Poi
       
        
                   
            |             
元素类型
            
Feature type
                       |             
填充颜色
            
Labels.
            
fill.
            
color
                       |             
文本大小
            
Labels.
            
fill.
            
weight
                       |             
描边颜色
            
Labels.
            
stroke.
            
color
                       |             
描边大小
            
Labels.
            
stroke.
            
weight
                       |             
图标类型
            
Icon.
            
icon-type
                     
                            
            |             
Airport
            
飞机场
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/ixYWBMARSwGaXctSX8B__A/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/oOk8QW5RTS-Q2aClUcNu2A/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/SHNruNfeQ8-Q_VEuTgsqgw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/Fs9PQIDRSpqdf8LnE6Ejlw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/1F3NpegCRt-7Il6w-D0WFA/zh-cn_image_0000002843778891.png)          
          
            |             
Automotive
            
汽修、充电桩、洗车等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/-EHbQWdGQgWmGd7IUH7URA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/jYH6pTvYQiaBeATRFI0RUw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/_EouADeITFK5Ai093mIYzA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/hIFRUcYITX6YCpWg0Jnybg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/QqR4zjnvTGmo_pw2pdsMFg/zh-cn_image_0000002843778891.png)          
          
            |             
Beauty
            
美容中心
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/JReRsywxRyKeMPph1C72WQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/EXxH4JtOQW6eySMrQhwH9w/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/dQa-FmObRSe4DyaoHD0P_w/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/95KgWbp5QyeOiL9AuTa0TQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/zUwBohc9Sz-pt2wQYg2rlw/zh-cn_image_0000002843778891.png)          
          
            |             
Business
            
公司、商业楼等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/mF-qYnGYSWuoFuGtCmhTHw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/jkIIQZtIQMeN5pRh0PN26w/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/ZV6EdqryRWawAjxkEbgEhw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/cbZrb8S4QvKsmdngmyEP1g/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/sjyHrW-3QKOCCiQIM6fj7g/zh-cn_image_0000002843778891.png)          
          
            |             
Eating&drinking
            
饮食快餐
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/vKyex3PGStaPG-3hzNu_iA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/YUpaMTWCQReyYDj5fxWfeQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/c3-wsjFzQ8m1leYc5A4Y6A/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/IC1U3SawTxaomth5M0LayA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/kq1nda8zQIuoPwbL3IAanA/zh-cn_image_0000002843778891.png)          
          
            |             
Health-care
            
医院、诊所、药店等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/wUX-_jB5Rdqca1E371RxWg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/pMtyXk9WR4ijTrtDZea7PA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/BgAUsAihS2a4ZNTYsHsRJg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/j67K8tqDTiiVCdeE4-SKpg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/6LzWrxxRQP-QXWCEzWIZAQ/zh-cn_image_0000002843778891.png)          
          
            |             
Leisure
            
休闲娱乐
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/nHG0rdggQeSPP_uD9AIftQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/DwwwbqflRt2gtHLnTVYBEQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/_ttSMa_rQbqAJ7P3dg8N3g/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/WeSx1cGsQK6Tm-1INtAkNg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/EJMaq_yYTcOOucaSNCl7Aw/zh-cn_image_0000002843778891.png)          
          
            |             
Lodging
            
酒店、住宿点
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/4HH1whfqSRm-Yzkn2GiUyg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/ir8zPMt1QlyvEFkwH2YDDQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/WQhatERhSXiPi7yXesoI1w/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/9tCF2yC1TB6JElisUClK3Q/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/Ra-294fFS7Gc5lS-H6pwCw/zh-cn_image_0000002843778891.png)          
          
            |             
Miscellaneous
            
自然地物
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/WAddbD34T9CpLAaNBnrmoA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/eJVUV3q2SQ-cM1V9cDb0vw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/LhB0CtMdRd24oUeZEZOGuQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/e4ltsLo0ReusKQyjzv7BnA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/O5EfbZyRRXCsN1LhGXwEcA/zh-cn_image_0000002843778891.png)          
          
            |             
Natural
            
山峰、森林等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/3LBCEK9XS06irrruh_fCxA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/-fSGb3bvSt6gtY4a9Oos8g/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/aPoWej3oTgeB_J3LXh-72w/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/0dac6oaUSaKqe9VtA-DG1w/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/eEDBTb1BRVuMJR0lVYvHFw/zh-cn_image_0000002843778891.png)          
          
            |             
Public-service
            
医院、诊所、药店等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/Zh1t2dAYRruPXGwXORImAQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/RTCBv_TYRoaRcfOEIGC11Q/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/tfq2sO_eQu6hOLqzC68W0g/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/CSXlquL9Te6iD6F1smjnzQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/kmzvj44JSv6LQwEP7htjmQ/zh-cn_image_0000002843778891.png)          
          
            |             
Railway
            
铁路
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/3AKtuNBFTPenu4jUL_U7mQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/kZvTeENFQZm0OPQqqBUJ9Q/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/h2jhXCNDRpukuneSB0w_1g/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/kx8q90HVQDqPS9P2eHmGGA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/SoJyIijXT0eRxAXnOay06g/zh-cn_image_0000002843778891.png)          
          
            |             
Shopping
            
购物中心、市场等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/xhmbZ5FmSdOWHbNW4F5v4g/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/hnSjrclWQB6Vvh4tBozuPQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/572187wdRMiSpEOPx9Tl9g/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/dRYcMWzGSQG-oHTaPx7RTw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/MT56D1DUTOm_XxWdyulukA/zh-cn_image_0000002843778891.png)          
          
            |             
Sports-outdoor
            
户外运动、爬山、骑车等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/pv8Z6xeARoidhYOY6d6mLg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/9ODOeK8qT-ixIR-mGwKKeA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/9D8SB92OTQWFQEM90py47Q/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/chRqnc0wQ02JlH3YYKjI8A/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/xGPQXph8QcevS1HjczkGyA/zh-cn_image_0000002843778891.png)          
          
            |             
Tourism
            
旅游景点、历史遗迹、教堂等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/t5eIJt7ITPizhvC6OU1cow/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/84oAQrztTAGBxa1k9rysZA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/t95p0KgLTaqmXU3_M46kGw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/jlmjMqzAQX2UUPKDhwU5mA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/AuzqoqD1SNGnnSGHTnj09g/zh-cn_image_0000002843778891.png)          
                 
       
      
      
-        
Road
       
        
                   
            |             
元素类型
            
Feature type
                       |             
填充颜色
            
Geometry.
            
fill.
            
color
                       |             
填充宽度
            
Geometry.
            
fill.
            
weight
                       |             
描边颜色
            
Geometry.
            
stroke.
            
color
                       |             
描边宽度
            
Geometry.
            
stroke.
            
weight
                       |             
填充颜色
            
Labels.
            
fill.
            
color
                       |             
文本大小
            
Labels.
            
fill.
            
weight
                       |             
描边颜色
            
Labels.
            
stroke.
            
color
                       |             
描边大小
            
Labels.
            
stroke.
            
weight
                       |             
图标类型
            
Icon.
            
icon-type
                     
                            
            |             
City-arterial
            
城市主干道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/OpSW4bgbTv-nxwvg5wPYgQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/EnWF9S8ARzuePnHzRy_6pg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/1yejpbj0S16WUAtYxNg1LA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/Kf8G8EqlRRamAuCo6MDGOQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/OcUFejiORYySUsbsS0bskA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/fO_Fe_gCTfOjQwdOQDGriA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/BS7_xnxESC-JP__zoD6vHg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/oia3LhUiTNSS2eO4HkU-YQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/pHAw67YKRVu_NJdHwteuQA/zh-cn_image_0000002843778891.png)          
          
            |             
Highway
            
城市高速
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/mJGW7tQERpGhlL2yH0qSqQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/mFaVjMxFSWK12myiVX-HmQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/Y5kxRBenTUK9Ve2WVbWnlg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/Ja7WqhE-RQ2zg6r7xNCP9w/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/c4cjndPKRJe0pjPrg7s_aA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/0sXNxqwvSMav8xDs36GJVg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/UCxcGKkiQZ6Lt_geEwyOSg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/hFPrK5DjQuWcOQ0K-zb88A/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/mvnN2D_SRhi-xU1VGqbpbA/zh-cn_image_0000002843778891.png)          
          
            |             
Minor-road
            
市区内支线等
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/v87D_04bSsOAoKwXoYgO_g/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/wUXCJwMGSE6k9_GBa-0t0w/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/NBidUMEAQq6w_jmVCfoqCA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/vbAegabRRe-_nU8R-Uo2aw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/sKIesnsXRk-HI_EmjkmGdQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/l2hexdEoTZSxFJUOpsHZMw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/Zcxf3Fq-TZmpbI6Tn1oiJg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/Fscs66yeQ6-h4jaFK8qptQ/zh-cn_image_0000002843778891.png)            | -          
          
            |             
National
            
国道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/k6QHPz9JT6eWXTpByOZOiA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/rhfQCtGZS8GuzYG3QXEpIQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/zc2KEpRSTdqqdClk2l5Xlg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/QL8sjqzUSYGk9gDHRaVV9g/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/VvEXl1cZRBCtiXA9X6Z8JA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/ERVReCOsR6Gd-1NNWUN01A/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/qoeuCWEQQ_mgSBA-L-bBrw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/1JEhckn4TAux8-N24TSr8Q/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/txVPpP_wTnOt9bvW_0Q8QQ/zh-cn_image_0000002843778891.png)          
          
            |             
Province
            
省道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/6N2kI_WRROe77CCheYyIcg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/LBhtajS7R9qYdiDIBa_TAA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/MZmXsh2iQl2uBgasiiYrag/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/xIdByzHNSNWGuvcLmOuG7g/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/e3b9G3uYSu-H-Hu_Sl2fUQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/VTjGQ4c2RBOL22p8rNXZ8w/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/JxDstZlGRe2oxRQBiWRBrQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/c9YuMweTQIeZ4DZXUcmP2A/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/Y7iOheORRU6ub25xcosAUA/zh-cn_image_0000002843778891.png)          
          
            |             
Sidewalk
            
人行道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/qEtEN4qLSAiHDATLjBGvyg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/3C0WRbyZRNeZeGRIr1LN2A/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/mOTa8bVWS7WjTb63fnFFIQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/QG2bTOUsT3i7sJ4IFI675A/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/tJOL0TOeTYaEyRepHWPUwA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/6Rz-mL_5RJOxNBHYmvnDfg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/0-MkPMKZS8qD91CzFlz0RA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/x9CCS5NkQl2_wNi_h9cA5g/zh-cn_image_0000002843778891.png)            | -          
                 
       
      
      
-        
Trafficinfo
       
        
                   
            |             
元素类型
            
Feature type
                       |             
填充颜色
            
Geometry.
            
fill.
            
color
                       |             
填充颜色
            
Labels.
            
fill.
            
color
                       |             
文本大小
            
Labels.
            
fill.
            
weight
                     
                            
            |             
Closed
            
封路
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/OMb1msZvSeiaHvEm9VHaAg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/XmsPuDUMSDKKMzmxgoApRA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/648qxlMHTCOj38u2hMKg5A/zh-cn_image_0000002843778891.png)          
                 
       
      
      
-        
Transit
       
        
                   
            |             
元素类型
            
Feature type
                       |             
填充颜色
            
Geometry.
            
fill.
            
color
                       |             
填充宽度
            
Geometry.
            
fill.
            
weight
                       |             
描边颜色
            
Geometry.
            
stroke.
            
color
                       |             
描边宽度
            
Geometry.
            
stroke.
            
weight
                       |             
填充颜色
            
Labels.
            
fill.
            
color
                       |             
文本大小
            
Labels.
            
fill.
            
weight
                       |             
描边颜色
            
Labels.
            
stroke.
            
color
                       |             
描边大小
            
Labels.
            
stroke.
            
weight
                       |             
图标类型
            
Icon.
            
icon-type
                     
                            
            |             
Airport
            
机场
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/RJy6_epnST6eX3LA54ePJA/zh-cn_image_0000002843778891.png)            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/wyok4Y2tQSqHhSVzXxHYCg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/HYfhsvsqSS2xrpGURPYd4w/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/a3Y3unlAS3unainFO59VZw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/edltWuinQpu1DNrsn-E1wA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/A0ifT2M5Qe6L-0zrB34Fwg/zh-cn_image_0000002843778891.png)          
          
            |             
Airport Runway
            
机场跑道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/TxxeH90vSMGPQDdJTR5ibA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/f7gRF0UkQU-OqTzvNBeLhg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/J_1CUVdKTvioRbNv6a1jQg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/b0PhkXHvTVyAkraVucs_9Q/zh-cn_image_0000002843778891.png)            | -            | -            | -            | -            | -          
          
            |             
Airport Runway Taxiway
            
机场跑道滑行道
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/sF7GuhNBSmST0ly8udx6gA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/RWfJqbfUTt6fFcyA2W_Txg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/CaLjqHZ7R5yGOalwb3JAJQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/yCvRlbfoT1OYuQpZ0enQ8Q/zh-cn_image_0000002843778891.png)            | -            | -            | -            | -            | -          
          
            |             
Bus
            
公交
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/tASxKBZdT0ahz9NDgHu5Jw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/lhdI845-RkisiFc9Przkig/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/euIvezYyQBy6FSIqeRrtYg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/_DF45sHlSz-tbKeuHyw1Fg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/GUYOT6gaS4WQf6Qm53JauQ/zh-cn_image_0000002843778891.png)          
          
            |             
Ferry-line
            
航线
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/gSTZu8u8TCiUlglFFzTTSQ/zh-cn_image_0000002843778891.png)            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/-o1Esp5TTWi_P4CkLUmEzQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/LELu7DilRSqArsB4hSMojA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/5TLVxlXZTqWCaMBLCGnZ5g/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/W5KmJyA2SjCiMUjw-xpxIg/zh-cn_image_0000002843778891.png)            | -          
          
            |             
Ferry-terminal
            
港口
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/U2gQeegCQm2hgxLD6hXk4g/zh-cn_image_0000002843778891.png)            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/yUfJuflYRyyJCKIa6jHoBQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/KoirlmIBSl-PcR4ZSCqMIA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/xgSwNiWZTXmN5kKYMpfXbg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/ZFYjd5NlTjuIGpgbZJPAow/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/EW1I7EBoTxGa-tgHJLv1_w/zh-cn_image_0000002843778891.png)          
          
            |             
Other
            
出租车、
            
出入口等
                       | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/ajldhTeOTfqRQn2TyF0ulQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/mV6xvpCiSxyH3z42EXq-EQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/cksTbseBRFqm-tdyRLcvhQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/hubj4eUwTK-5Hb_p5Kyx9w/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/BUVrAjsITPC0IpzKcqa1DQ/zh-cn_image_0000002843778891.png)          
          
            |             
Rail-station
            
火车站、
            
高铁站
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/sM2jCNjmT7iepaW8X__g0A/zh-cn_image_0000002843778891.png)            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/TGzXBaUPRsKSLFOTO2QIZA/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/Kc9xvmPOTdys1Qcrb9pWXQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/oN_L-JNvRsaPXsfkksan_g/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/7eo5JyuwQ4W7bM5qEWz6Rw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/naCJct7NTVSKHvfl8zCGMA/zh-cn_image_0000002843778891.png)          
          
            |             
Railway
            
铁路线、
            
高铁线
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/Fb3r2EGRQXOD9v86ttH5Ig/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/EvhZSANuTU2s-BiCRFYluQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/EZXuLETMQQGdODK3bLvwzg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/esvnsrmfRu231cHYqILKjw/zh-cn_image_0000002843778891.png)            | -            | -            | -            | -            | -          
          
            |             
Subway
            
地铁
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/csBZ-kGESBSkO0tBnEif1Q/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/vv5piB9PRYe86HVSteV92Q/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/0qemjZKbTxSfrZaXmk1WPw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/mn0PG9gOT0W34gGKyW-HYg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/aS41aHuWQkiSXaJKG6ZAPg/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/2Q7hvUB3S-CSIKGpykhZ3g/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/XKTShiM0TEWsZd46Mbqsng/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/PiiQgwmhSn6WKLKHdVKlSQ/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/pubxGxi4Su6pEsZKv2PONw/zh-cn_image_0000002843778891.png)          
          
            |             
Traffic_light
            
交通灯
                       | -            | -            | -            | -            | -            | -            | -            | -            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/5d-Lthp-R0G41nNLjz39RA/zh-cn_image_0000002843778891.png)          
                 
       
      
      
-        
Water
       
        
                   
            |             
元素类型
            
Feature type
                       |             
填充颜色
            
Geometry.
            
fill.
            
color
                       |             
填充颜色
            
Labels.
            
fill.
            
color
                       |             
文本大小
            
Labels.
            
fill.
            
weight
                     
                            
            |             
Ocean
            
水系、海洋、湖泊、河流
                       | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/RgDKlELnR-2pZTofgBywtw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/o3ov-LcyRu6xObtdAHj0Vw/zh-cn_image_0000002843778891.png)            | ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/H-TIG8tpRgKMai46GqncMg/zh-cn_image_0000002843778891.png)
