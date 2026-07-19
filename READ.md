      Epoch    GPU_mem   box_loss  pose_loss  kobj_loss   cls_loss   dfl_loss   rle_loss  Instances       Size
     97/100      4.82G      1.235     0.9739    0.07563     0.5498   0.004295      3.962          5        640: 100% ━━━━━━━━━━━━ 14/14 5.4it/s 2.6s
                 Class     Images  Instances      Box(P          R      mAP50  mAP50-95)     Pose(P          R      mAP50  mAP50-95): 100% ━━━━━━━━━━━━ 1/1 11.8it/s 0.1s
                   all         18         15      0.589      0.574      0.553      0.237       0.67       0.64      0.655      0.371

      Epoch    GPU_mem   box_loss  pose_loss  kobj_loss   cls_loss   dfl_loss   rle_loss  Instances       Size
     98/100      4.82G      1.229     0.9426    0.09344     0.5525   0.004344      3.937          7        640: 100% ━━━━━━━━━━━━ 14/14 4.7it/s 3.0s
                 Class     Images  Instances      Box(P          R      mAP50  mAP50-95)     Pose(P          R      mAP50  mAP50-95): 100% ━━━━━━━━━━━━ 1/1 11.8it/s 0.1s
                   all         18         15      0.609      0.551       0.56      0.245      0.688      0.633      0.651      0.394

      Epoch    GPU_mem   box_loss  pose_loss  kobj_loss   cls_loss   dfl_loss   rle_loss  Instances       Size
     99/100      4.82G        1.2      1.084    0.08861     0.5587   0.004408      4.128          8        640: 100% ━━━━━━━━━━━━ 14/14 5.3it/s 2.6s
                 Class     Images  Instances      Box(P          R      mAP50  mAP50-95)     Pose(P          R      mAP50  mAP50-95): 100% ━━━━━━━━━━━━ 1/1 13.4it/s 0.1s
                   all         18         15      0.598      0.492       0.56      0.245       0.69      0.595       0.65      0.394

      Epoch    GPU_mem   box_loss  pose_loss  kobj_loss   cls_loss   dfl_loss   rle_loss  Instances       Size
    100/100      4.82G      1.163     0.9905     0.1074     0.5403   0.004321      3.796          7        640: 100% ━━━━━━━━━━━━ 14/14 4.9it/s 2.8s
                 Class     Images  Instances      Box(P          R      mAP50  mAP50-95)     Pose(P          R      mAP50  mAP50-95): 100% ━━━━━━━━━━━━ 1/1 13.2it/s 0.1s
                   all         18         15      0.599      0.473      0.562      0.248      0.695      0.565      0.652      0.398

100 epochs completed in 0.103 hours.
Optimizer stripped from D:\Code\Python\ObjectDetection\runs\pose\train6\weights\last.pt, 21.6MB
Optimizer stripped from D:\Code\Python\ObjectDetection\runs\pose\train6\weights\best.pt, 21.6MB

Validating D:\Code\Python\ObjectDetection\runs\pose\train6\weights\best.pt...
Ultralytics 8.4.24  Python-3.13.12 torch-2.12.0.dev20260321+cu128 CUDA:0 (NVIDIA GeForce RTX 5070, 12227MiB)
YOLO26s-pose summary (fused): 132 layers, 9,753,624 parameters, 0 gradients, 21.5 GFLOPs
                 Class     Images  Instances      Box(P          R      mAP50  mAP50-95)     Pose(P          R      mAP50  mAP50-95): 100% ━━━━━━━━━━━━ 1/1 15.0it/s 0.1s
                   all         18         15      0.599      0.476      0.561      0.248      0.695      0.564      0.651      0.403
                 enemy          6          8      0.397      0.375      0.289      0.159      0.391      0.375      0.306       0.17
                friend          6          7      0.801      0.577      0.832      0.336          1      0.753      0.995      0.636
Speed: 0.1ms preprocess, 0.9ms inference, 0.0ms loss, 0.2ms postprocess per image
Results saved to D:\Code\Python\ObjectDetection\runs\pose\train6

Process finished with exit code 0