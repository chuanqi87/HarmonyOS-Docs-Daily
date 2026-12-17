[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-vibrator-0000002365996976)

[]()[]()  
# 震动
 

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/CdthG4hrRm6XVOUrPrWedg/note_3.0-zh-cn.png) 

从1078版本开始，接口前缀由hbs修改为qg，原hbs仍支持。
 

 
[]()[]()
#### 接口定义
 


 | 
接口
   | 
描述
  
  
 | 
[qg.vibrateShort(Object object)](#section19173334114015)
   | 
使手机发生较短时间的振动（15ms）。
  
 
 | 
[qg.vibrateLong(Object object)](#section7538932164116)
   | 
使手机发生较长时间的振动（400ms）。
  
  
 
 
 
[]()[]()
#### [h2]qg.vibrateShort(Object object)


- 描述
[]()[]()使手机发生较短时间的振动（15 ms）。
 

- 参数object 


 | 
参数
   | 
类型
   | 
必填(M)/选填(O)
   | 
说明
  
  
 | 
success
   | 
function
   | 
O
   | 
接口调用成功的回调函数。
  
 
 | 
fail
   | 
function
   | 
O
   | 
接口调用失败的回调函数。
  
 
 | 
complete
   | 
function
   | 
O
   | 
若有函数传入，将在成功、失败后调用该函数。
  
  
 
 

- 示例代码
```screen
qg.vibrateShort({
        success : function () {
                console.log("vibrateShort success");
        },
        fail:function(){
                console.log("vibrateShort fail");
        },
        complete:function() {
                console.log("vibrateShort complete");
        }
});
```
 

 
 
[]()[]()
#### [h2]qg.vibrateLong(Object object)


- 描述
[]()[]()使手机发生较长时间的振动（400 ms）。
 

- 参数object 


 | 
参数
   | 
类型
   | 
必填(M)/选填(O)
   | 
说明
  
  
 | 
success
   | 
function
   | 
O
   | 
接口调用成功的回调函数。
  
 
 | 
fail
   | 
function
   | 
O
   | 
接口调用失败的回调函数。
  
 
 | 
complete
   | 
function
   | 
O
   | 
若有函数传入，将在成功、失败后调用该函数。
  
  
 
 

- 示例代码
```screen
qg.vibrateLong({
        success : function () {
                console.log("vibrateLong success" );
        },
        fail:function(){
                console.log("vibrateLong fail");
        },
        complete:function() {
                console.log("vibrateLong complete");
        }
});
```
