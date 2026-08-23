no = 11
print("value of no is : ", no)
print("ID of no is : ",id(no))
print("Type of no is : ",type(no))


# public class NumberInfo {
#     public static void main(String[] args) {
#         int no = 11;

#         // Print value
#         System.out.println("Value of no is : " + no);

#         // Print ID (Java doesn't have id() like Python, but we can use hashCode)
#         System.out.println("ID of no is : " + Integer.valueOf(no).hashCode());

#         // Print Type (Java is statically typed, but we can check the class)
#  When you cast int to Object, Java automatically boxes it into an Integer object, so getClass().getSimpleName() returns "Integer".
#         System.out.println("Type of no is : " + ((Object)no).getClass().getSimpleName());
#     }
# }
