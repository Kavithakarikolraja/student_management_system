/*
Problem: Longest Repeating Character Replacement (LeetCode #424) 
Input: An uppercase English string s (e.g., "AABABBA") and an integer k (e.g., 1). 
Output: The length of the longest substring containing the same letter you can get after changing at most 
k characters (4 for "AABABBA" with k = 1). 

Target Complexity: \(O(N)\) time, \(O(1)\) space (since the alphabet size is fixed at 26). 
*/
import java.util.*;
class MaxLengthWithReplacement
{ 

	public static int maxLength(String s,int k)
	{
		Map<Character,Integer> map = new HashMap<>();
		
		int left = 0;
		int maxLen = 0;
		int maxFreq = 0;
		
		for(int right = 0; right < s.length(); right++)
		{
			map.put(s.charAt(right),map.getOrDefault(s.charAt(right),0)+1);
			maxFreq = Math.max(maxFreq,map.get(s.charAt(right)));
			int validity = (right-left+1)- maxFreq;
			if(validity > k)
			{
				int val = map.get(s.charAt(left));
				map.replace(s.charAt(left),val-1);
				left++;
			}
			
			maxLen = Math.max(maxLen,right-left+1);
		}
		return maxLen;
	}
	public static void main(String[] args)
	{
		Scanner sc = new Scanner(System.in);
		String s = sc.nextLine();
		
		int k = sc.nextInt();
		
		System.out.print(maxLength(s,k));
	}
}