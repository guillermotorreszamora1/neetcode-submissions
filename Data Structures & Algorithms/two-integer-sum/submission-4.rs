impl Solution {
    pub fn two_sum(nums: Vec<i32>, target: i32) -> Vec<i32> {
        let mut solution: Vec<i32> = vec![];
        for i in 0..nums.len() {
            for j in i+1..nums.len() {
                if target == nums.get(i).unwrap() + nums.get(j).unwrap() {
                    solution.push(i as i32);
                    solution.push(j as i32);
                    return solution
                }
            }
        }

        solution
    }
}
