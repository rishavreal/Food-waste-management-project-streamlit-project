
select p.City, count(Receiver_ID) as receiver_count, count(Provider_ID) as provider_count
from uses.receivers_data as r
join uses.providers_data_clean as p
on r.City = p.City
Group by City;

select City, COUNT(*) as provider_count
FROM uses.providers_data_clean
Group by City
Order by provider_count DESC
limit 1;

select City, Contact
from uses.providers_data_clean
Where City in (select distinct City
                 from uses.providers_data_clean);

select Receiver_ID, count(*) Number_of_claims
from uses.claims_data
group by Receiver_ID
order by Number_of_claims DESC
limit 4;

select sum(Quantity) as total_quantity
from uses.food_listings_data;

select p.City as City, count(Food_Name) as food_listings_count
from uses.food_listings_data f
inner join uses.providers_data_clean p 
on f.Provider_ID = p.Provider_ID
group by p.City
order by food_listings_count DESC
limit 1;

select Food_Type, count(Food_Type) COUNT
from food_listings_data
Group by Food_Type
Order by COUNT DESC;

select f.Food_Name, count(c.Status) Total_Claims 
from claims_data c
join food_listings_data f 
on c.Food_ID = f.Food_ID
GROUP BY f.Food_Name
ORDER BY Total_Claims DESC;

select p.Provider_ID,p.Name, count(c.Status)Total_Successful_Claims 
from providers_data_clean p
join food_listings_data f on p.Provider_Id= f.Provider_ID
join claims_data c on f.Food_ID = c.Food_ID
where c.Status = 'Completed' 
GROUP BY p.Provider_ID, p.Name
ORDER BY Total_Successful_Claims DESC;

select c.Status, Round((select count(c.Food_ID)*100/(select count(Status) from claims_data)),2) percentage
from claims_data c
join food_listings_data f on c.FOOD_ID = f.Food_ID
Group by c.Status;

select Receiver_ID,Round((select count(Status) from claims_data)/count(Receiver_ID),1) Average_Claims
from claims_data
where Status in ('pending','completed')
group by Receiver_ID;

select Meal_Type, count(Status) as claims
from food_listings_data f
join claims_data c on f.Food_ID= c.Food_ID
group by Meal_Type
Order by claims DESC;

select f.Provider_ID, p.Name as Provider_Name, sum(f.Quantity)Total_Quantity_of_Food_donated
from food_listings_data f 
join providers_data_clean p 
on f.Provider_ID= P.Provider_ID
Group by f.Provider_ID, Provider_Name
Order by Total_Quantity_of_Food_donated DESC;