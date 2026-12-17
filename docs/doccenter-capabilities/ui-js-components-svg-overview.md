[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-js-components-svg-overview)

[]()[]()   
# 基础知识
   
    
svg组件主要作为svg画布的根节点使用，也可以在svg中嵌套使用。具体用法请参考[svg](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-svg)。
    
     ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/OKLTJQASRhyHiQxpwiQrtw/note_3.0-zh-cn.png)      
      
svg父组件或者svg组件需要定义宽高值，否则不进行绘制。
     
    
    
     []()[]()     
#### 创建svg组件
     
在pages/index目录下的hml文件中创建一个svg组件。
     
```html
<!-- xxx.hml -->
<div class="container">
  <svg width="400" height="400">  </svg>
</div>
```
     
```css
/* xxx.css */
.container{
  width: 100%;
  height: 100%;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background-color: #F1F3F5;
}
svg{
  background-color: blue;
}
```
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/mlpkRHOmRNS3cFh_Yh7_kg/zh-cn_image_0000002806145370.png)
    
    
     []()[]()     
#### 设置属性
     
通过设置width、height、x、y和viewBox属性为svg设置宽度、高度、x轴坐标、y轴坐标和svg视口。
     
```html
<!-- xxx.hml -->
<div class="container">
  <svg width="400" height="400" viewBox="0 0 100 100">    
    <svg class="rect" width="100" height="100" x="20" y="10">    
    </svg>  
  </svg>
</div>
```
     
```css
/* xxx.css */
.container{
  width: 100%;
  height: 100%;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background-color: #F1F3F5;
}
svg{
  background-color: yellow;
}
.rect{
  background-color: red;
}
```
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/AlnmZoFlT7yRiKBXHTB13A/zh-cn_image_0000002834385127.png)
     
      ![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/dbVqMaJSTeWeTP74XhwqPw/note_3.0-zh-cn.png)       
       
        
-          
x和y设置的是当前svg的x轴和y轴坐标，如果当前svg为根节点，x轴和y轴属性无效。
        
        
-          
viewBox的宽高和svg的宽高不一致，会以中心对齐进行缩放。
