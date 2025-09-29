#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GIF去重工具
检测并删除stickers_output文件夹中的重复GIF动图
基于文件内容比较，保留最早创建的文件
"""

import os
import hashlib
import time
from datetime import datetime
import logging
from pathlib import Path
from typing import Dict, List, Tuple

# 配置日志
def setup_logging():
    """设置日志配置"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('gif_deduplication.log', encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger('gif_deduplicator')

def get_file_hash(file_path: str, chunk_size: int = 8192) -> str:
    """
    计算文件的MD5哈希值（内存友好，支持大文件）
    
    Args:
        file_path: 文件路径
        chunk_size: 每次读取的块大小
    
    Returns:
        MD5哈希值字符串
    """
    hash_md5 = hashlib.md5()
    try:
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(chunk_size), b""):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()
    except (IOError, OSError) as e:
        logging.error(f"读取文件失败: {file_path} - {e}")
        return None

def get_file_creation_time(file_path: str) -> float:
    """
    获取文件的创建时间
    
    Args:
        file_path: 文件路径
    
    Returns:
        创建时间的时间戳
    """
    try:
        stat = os.stat(file_path)
        # 优先使用创建时间，如果不可用则使用修改时间
        return stat.st_birthtime if hasattr(stat, 'st_birthtime') else stat.st_mtime
    except OSError as e:
        logging.error(f"获取文件时间失败: {file_path} - {e}")
        return float('inf')

def find_gif_files(directory: str) -> List[str]:
    """
    查找目录中的所有GIF文件
    
    Args:
        directory: 目录路径
    
    Returns:
        GIF文件路径列表
    """
    gif_files = []
    try:
        for root, _, files in os.walk(directory):
            for file in files:
                if file.lower().endswith('.gif'):
                    gif_files.append(os.path.join(root, file))
        logging.info(f"找到 {len(gif_files)} 个GIF文件")
        return gif_files
    except OSError as e:
        logging.error(f"遍历目录失败: {directory} - {e}")
        return []

def find_duplicate_gifs(gif_files: List[str]) -> Dict[str, List[Tuple[str, float]]]:
    """
    查找重复的GIF文件
    
    Args:
        gif_files: GIF文件路径列表
    
    Returns:
        字典：哈希值 -> [(文件路径, 创建时间), ...]
    """
    hash_to_files = {}
    total_files = len(gif_files)
    
    logging.info("开始计算文件哈希值...")
    
    for i, file_path in enumerate(gif_files, 1):
        if i % 50 == 0 or i == total_files:
            logging.info(f"进度: {i}/{total_files} ({i/total_files*100:.1f}%)")
        
        file_hash = get_file_hash(file_path)
        if file_hash is None:
            continue
            
        creation_time = get_file_creation_time(file_path)
        
        if file_hash not in hash_to_files:
            hash_to_files[file_hash] = []
        
        hash_to_files[file_hash].append((file_path, creation_time))
    
    # 只保留有重复的文件
    duplicates = {h: files for h, files in hash_to_files.items() if len(files) > 1}
    
    logging.info(f"发现 {len(duplicates)} 组重复文件")
    return duplicates

def delete_duplicates(duplicates: Dict[str, List[Tuple[str, float]]]) -> Dict[str, List[str]]:
    """
    删除重复文件，保留最早创建的文件
    
    Args:
        duplicates: 重复文件字典
    
    Returns:
        删除的文件信息字典
    """
    deletion_summary = {
        'total_groups': len(duplicates),
        'files_deleted': 0,
        'space_saved': 0,
        'deleted_files': []
    }
    
    for file_hash, files in duplicates.items():
        # 按创建时间排序（最早的排第一）
        files.sort(key=lambda x: x[1])
        
        # 保留最早的文件，删除其他重复文件
        original_file = files[0][0]
        duplicate_files = files[1:]
        
        logging.info(f"重复组 {file_hash}:")
        logging.info(f"  保留: {original_file} (创建时间: {datetime.fromtimestamp(files[0][1])})")
        
        for dup_file, dup_time in duplicate_files:
            try:
                file_size = os.path.getsize(dup_file)
                os.remove(dup_file)
                
                deletion_summary['files_deleted'] += 1
                deletion_summary['space_saved'] += file_size
                deletion_summary['deleted_files'].append(dup_file)
                
                logging.info(f"  删除: {dup_file} (创建时间: {datetime.fromtimestamp(dup_time)})")
                logging.info(f"  释放空间: {file_size} 字节")
                
            except OSError as e:
                logging.error(f"删除文件失败: {dup_file} - {e}")
    
    return deletion_summary

def main():
    """主函数"""
    logger = setup_logging()
    
    # 目标目录
    target_directory = "stickers_output_20250927_011257"
    
    if not os.path.exists(target_directory):
        logging.error(f"目标目录不存在: {target_directory}")
        return
    
    logging.info("=" * 60)
    logging.info("GIF去重工具开始运行")
    logging.info("=" * 60)
    
    # 查找所有GIF文件
    gif_files = find_gif_files(target_directory)
    if not gif_files:
        logging.warning("未找到GIF文件")
        return
    
    # 查找重复文件
    duplicates = find_duplicate_gifs(gif_files)
    
    if not duplicates:
        logging.info("未发现重复文件")
        return
    
    # 显示重复文件统计
    total_duplicate_files = sum(len(files) for files in duplicates.values())
    logging.info(f"发现 {len(duplicates)} 组重复文件，共 {total_duplicate_files} 个文件")
    
    # 确认是否继续删除
    response = input("是否继续删除重复文件？(y/N): ").strip().lower()
    if response not in ('y', 'yes'):
        logging.info("用户取消操作")
        return
    
    # 删除重复文件
    deletion_summary = delete_duplicates(duplicates)
    
    # 输出总结
    logging.info("=" * 60)
    logging.info("去重操作完成")
    logging.info("=" * 60)
    logging.info(f"处理组数: {deletion_summary['total_groups']}")
    logging.info(f"删除文件数: {deletion_summary['files_deleted']}")
    logging.info(f"释放空间: {deletion_summary['space_saved']} 字节 ({deletion_summary['space_saved']/1024/1024:.2f} MB)")
    
    # 保存删除文件列表
    with open('deleted_files_list.txt', 'w', encoding='utf-8') as f:
        f.write("删除的文件列表:\n")
        f.write("=" * 50 + "\n")
        for file_path in deletion_summary['deleted_files']:
            f.write(f"{file_path}\n")
    
    logging.info(f"删除文件列表已保存到: deleted_files_list.txt")
    logging.info(f"详细日志已保存到: gif_deduplication.log")

if __name__ == "__main__":
    main()