#Strategy desing patterm
#Task: Developinp ecommerce application where customers are able to use different payment methods.
#Information: Each payment has different implementation.
#Goal: Pay for an order.

#>PaymentMethod(Strategy)
#>CreditCardPayment, PaypalPayment, BitcoinPayment(ConcreteStrategies)
#>ShoppingCart(Context)
