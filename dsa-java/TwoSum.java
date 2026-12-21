/*
1. Java DSA (HashMap / Two-Sum Variant — 15 Mins):
	• Problem: Given an integer array nums and an integer target, return true if there exist 
	two distinct indices i and j such that nums[i] + nums[j] == target, otherwise false.
	• Constraint: Must run in O(n) time using a HashSet or HashMap.
*/
import java.util.*;
class TwoSum
{
	public static boolean found(int[] arr,int target)
	{
		Map<Integer,Integer> map = new HashMap<>();
		
		for(int index = 0; index < arr.length; index++)
		{
			map.put(arr[index],map.getOrDefault(arr[index],0)+1);
		}
		
		for(int index = 0 ; index < arr.length; index++)
		{
			int bal = target-arr[index];
			if(bal==arr[index] && map.get(arr[index])>1 )
			{
				return true;
			}
			else if(bal!= arr[index] && map.containsKey(bal))
			{
			return true;
			}
			
		}
		return false;
	}
	public static void main(String[] args)
	{
		Scanner sc = new Scanner(System.in);
		int noe = sc.nextInt();
		int[] arr  = new int[noe];
		
		for(int index = 0; index < noe; index++)
		{
			arr[index] = sc.nextInt();
		}
		
		int target = sc.nextInt();
		
		System.out.print(found(arr,target));
	}
}