# 牙的点云, 需要得到牙的上面的凸凹的那个部分, 点云分割任务!!!!!!!



import open3d
# Source - https://stackoverflow.com/q
# Posted by lambruscoAcido, modified by community. See post 'Timeline' for change history
# Retrieved 2025-11-08, License - CC BY-SA 4.0

import open3d as o3d


mesh = o3d.io.read_triangle_mesh('aa.stl')


pcd = mesh.sample_points_uniformly(number_of_points=200000)

import copy
pcd2=copy.deepcopy(pcd)

FOR1 = o3d.geometry.TriangleMesh.create_coordinate_frame(size=10, origin=[0, 0, 0])




import numpy as np

#   #只要z最大的.
# log1=np.asarray(pcd.points)[:, 2] > 阈值1 
# log2=np.asarray(pcd.points)[:, 2] < 阈值
# log3=np.logical_and(log1,log2)
# indices = np.where(  log3 )[0] # 只要z坐标大于0的点
# pcd = pcd.select_by_index(indices)







# NpPoints = np.asarray(pcd.points)
# # 计算法线
# pcd.estimate_normals(search_param=o3d.geometry.KDTreeSearchParamKNN(knn=2))
 
# # 进行平面提取
# plane_params = pcd.detect_planar_patches(normal_variance_threshold_deg=60,
#                                               coplanarity_deg=75,
#                                               outlier_ratio=0.75,
                                          
#                                               min_num_points=10,
#                                          search_param=o3d.geometry.KDTreeSearchParamKNN(knn=2))


# print(1)
center = pcd.get_center()
print(f"平移前中心点坐标：{center}")

# 3. 平移到原点（所有点减去中心点坐标）
# translate 函数的参数：translation = -center（反向平移中心点到原点）
pcd.translate(-center)




def 点云遮挡剔除(pcd):
    # 计算包围盒对角线长度
    diameter = np.linalg.norm(np.asarray(pcd.get_max_bound()) - np.asarray(pcd.get_min_bound()))
    print(f"包围盒对角线长度：{diameter}")
    # 设置相机参数
    o=np.asarray(pcd.points)
    d= np.asarray(pcd.points)
    d= abs(d[:, 0])+abs(d[:,1])
    p=d.argsort()
    sorted_arr = o[p]
    c=sorted_arr[0:100]
    print(1)

    
    
    
    
    diameter=np.asarray(pcd.points)[:,2].max()*1.5
    
    camera = [0, 0, diameter]
    radius = diameter * 300
    _, pt_map = pcd.hidden_point_removal(camera, radius)
    pcd = pcd.select_by_index(pt_map)

    
    # 生成索引，例如选择所有z坐标大于0的点
    indices = np.where(np.asarray(pcd.points)[:, 2] > 0)[0] # 只要z坐标大于0的点
    pcd = pcd.select_by_index(indices)
    return pcd


pcd=点云遮挡剔除(pcd)



# 我们先假设, z轴正方形就是 就是牙的顶部方向.
o3d.visualization.draw_geometries([pcd2,pcd,FOR1])