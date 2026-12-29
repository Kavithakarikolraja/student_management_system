/*


1. Java DSA (12:13 – 12:38 PM — 25 mins): Longest Substring Without Repeating Characters

• Goal: Return the length of the longest substring without duplicate characters in O(N) time.
• Test Cases:
	• "abcabcbb" → 3 ("abc")
	• "bbbbb" → 1 ("b")
	• "pwwkew" → 3 ("wke")

*/
import java.util.*;

class LongestSubString
{
	
	public static String longestSubString(String s)
	{
		
		if(s == null||s.length()==0)
		{
			return "";
		}
		
		Map<Character,Integer> map = new HashMap<>();
		int size = 0;
		int bestStart = 0;
		
		
		int start = 0;
		int end = 0;
		
		while(end < s.length())
		{
			char c = s.charAt(end);
			if(!map.containsKey(c))
			{
				map.put(c,end);
				end++;
			}
			else
			{
				int pos = map.get(c);
				start = Math.max(start,pos+1);
				map.replace(c,end);
				end++;
				
			}
			if(size<end-start)
			{
				size = end-start;
				bestStart = start;
				
			}
		}
		
		return s.substring(bestStart,bestStart+size);
	}
	public static void main(String[] args)
	{
		Scanner sc = new Scanner(System.in);
		String s = sc.nextLine();
		
		System.out.println("The longest Sub String is "+longestSubString(s));
	}
}