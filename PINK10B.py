#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int main() {
    // 1. 建立名單：來源自夏1_2座位表PDF 
    // 包含 20黃柏瑞、14郭承叡、3吳亭葦等共 28 位學生 
    char *names[] = {
        "20黃柏瑞", "14郭承叡", "3吳亭葦", "7宋禹潔", "15張谷杉",
        "5吳瑾瑜", "9李忻", "29顏子旅", "10李維", "17張楚楚", "16陳永軍",
        "26劉樂", "1吳采軒", "18游朝翔", "22黃翔澤", "21陳彥寧", "25葉明寬",
        "11李沁恩", "24劉品佑", "23黃祺方", "2任為謙", "30黨宜安", "27謝欣妤",
        "13林霏", "8李羿宸", "4吳元希", "12洪軒平", "28簡向晨"
    };
    int total_students = 28; 

    // 2. 座位佈局：第一排 5 人，其餘三排 6 人，最後一排 5 人 
    int layout[] = {5, 6, 6, 6, 5}; 
    int total_rows = 5;

    // 3. 初始化隨機數種子
    srand(time(NULL));

    // 4. 洗牌 (Fisher-Yates Shuffle)
    for (int i = total_students - 1; i > 0; i--) {
        int j = rand() % (i + 1);
        char *temp = names[i];
        names[i] = names[j];
        names[j] = temp;
    }

    // 5. 印出隨機後的座位表
    printf("========== 夏1_2 隨機座位表 ==========\n\n");
    printf("              [ 講  台 ]\n\n");

    int current = 0;
    for (int r = 0; r < total_rows; r++) {
        printf("第 %d 排: ", r + 1);
        for (int c = 0; c < layout[r]; c++) {
            if (current < total_students) {
                // 使用 %-10s 確保中文名字對齊 
                printf("%-10s ", names[current]);
                current++;
            }
        }
        printf("\n\n");
    }
    printf("======================================\n");
    
    return 0;
}
