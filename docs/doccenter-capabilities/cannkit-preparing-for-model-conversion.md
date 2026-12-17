[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-preparing-for-model-conversion)

[]()[]()  
# 模型转换前准备
 

CANN Kit当前仅支持Caffe、TensorFlow、ONNX和MindSpore模型转换为离线模型，其他格式的模型需要开发者自行转换为CANN Kit支持的模型格式。
 

- 
准备训练好的Caffe、TensorFlow、ONNX等模型。例如：[Caffe SqueezeNet V1.0](https://github.com/forresti/SqueezeNet)模型。
  

- 
参考[CANN工具包安装流程](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-preparations#cann工具包安装流程)安装CANN工具包，使用CANN包中的ATC工具，将TensorFlow或Caffe模型转换为IR模型，使用方式请参见[模型转换示例](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-model-conversion-example)。
  

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/ZfQNew9TT-qwvMYAnwcxfQ/note_3.0-zh-cn.png) 
 
若TensorFlow或Caffe模型过大，可以在ATC转换之前使用轻量化工具（tools_dopt），使用方式请参见[模型轻量化](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-lightweight-tool-overview)。
