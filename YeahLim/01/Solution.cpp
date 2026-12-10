#include <bits/stdc++.h>

using namespace std;

vector<int> solution(vector<string> name, vector<int> yearning, vector<vector<string>> photo) {
    
    // 1. 점수 데이터화
    map<string, int> score;
    for (int i = 0; i < name.size(); i++) {
        score.insert({name[i], yearning[i]});
    }
    
    // 2. 점수 계산    
    vector<int> answer(photo.size(), 0);
    for (int i = 0; i < photo.size(); i++) {
        
        for (string ph : photo[i]) {
            answer[i] += score[ph];
        }
        
    }
    
    return answer;
}