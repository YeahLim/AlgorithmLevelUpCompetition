import java.util.*;

class Solution {
    public int[] solution(String[] name, int[] yearning, String[][] photo) {
        
        // 1. 점수 데이터화
        Map<String, Integer> score = new HashMap<>();
        
        for (int i = 0; i < name.length; i++) {
            score.put(name[i], yearning[i]);
        }
        
        // 2. 각 배열마다 점수 구하기
        int[] answer = new int[photo.length];
        for (int i = 0; i < photo.length; i++) {
            for (String ph : photo[i]) {
                if (score.containsKey(ph)) {
                    answer[i] += score.get(ph);
                }
            }
        }
        
        return answer;
    }
}