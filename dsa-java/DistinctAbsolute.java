/*

Part 1: Java DSA (O(n) HashMap / Array — 15 Mins)

• Problem: Given an integer array nums and an integer k, return true if there are two distinct indices i and j in the array such that nums[i] == nums[j] 
and Math.abs(i - j) <= k, otherwise return false. (LeetCode #219 — Contains Duplicate II)
• Example: nums = [1, 2, 3, 1], k = 3 → true (|0 - 3| = 3 <= 3); nums = [1, 2, 3, 1, 2, 3], k = 2 → false.
• Constraint: Must run in O(n) time using a HashMap<Integer, Integer> (storing each number's most recent index!).

*/
import java.util.*;
public class DistinctAbsolute
{
	public static boolean distinctAbsolute(int[] arr,int k)
	{
		Map<Integer,Integer> map = new HashMap<>();
		
		for(int index = 0; index< arr.length; index++)
		{
			
				
			if(map.containsKey(arr[index]))
			{
				int position = map.get(arr[index]);
				if(Math.abs(index-position) <= k)
				{
					return true;
				}
			}
			map.put(arr[index],index);
		}
		
		return false;
	}
	public static void main(String[] args)
	{
		Scanner sc = new Scanner(System.in);
		int noe = sc.nextInt();
		int[] arr = new int[noe];
		
		for(int index = 0; index < noe; index++)
		{
			arr[index] = sc.nextInt();
		}
		
		int k = sc.nextInt();
		
		System.out.print(distinctAbsolute(arr,k));
	}
}