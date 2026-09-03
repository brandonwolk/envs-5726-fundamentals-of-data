 #import libraries
import datetime
import statistics

#class command
class PreySample:
    #define input properties in the init method
    def __init__(self, full_species_name, delta13c_list, tissue_description, sample_date_utc):
        self.full_species_name = full_species_name
        self.delta13c_list = delta13c_list
        self.tissue_description = tissue_description
        self.sample_date_utc = sample_date_utc

#each calculation or data conversion can be done in a method
    def get_common_name(self):
        #split the string at the open parenthesis and take the first part
        return self.full_species_name.split('(')[0]

    def get_scientific_name(self):
        return self.full_species_name.split('(')[1].replace(')','')

    def get_average_delta13c(self):
        #return the mean of the list property
        return statistics.mean(self.delta13c_list)

    def get_tissue_count(self):
        #split the string by commas and get the length (count) of the resulting list
        return len(self.tissue_description.split(','))

    def get_sample_date(self):
        # datetime.strptime converts strings into datetime by defining custom formats
        return datetime.datetime.strptime(self.sample_date_utc, '%Y-%m-%dT%H:%M:%SZ')

#methods can take in other parameters besides self
    def get_discrimination_factor(self, predator_delta13c):
     #we can refer to other methods in the class by using self.method()
        return predator_delta13c - self.get_average_delta13c()

#testing my class
#creating an instance of this class, we can pass values into our input parameters
sample1 = PreySample(
    full_species_name = "Harbor Seal (Phoca vitulina)",
    delta13c_list = [-12.4, -11.3, -10.6, -13.5, 15.8],
    tissue_description = "Bone collagen, Bone collagen, Muscle, Skin",
    sample_date_utc = '2020-11-16T04:25:03Z')

sample2 = PreySample(
    full_species_name = "Pacific pomfret (Brama japonica)",
    delta13c_list = [-16.1, -17.8, -19.6, -19.1, -18.0],
    tissue_description = 'Whole animal',
    sample_date_utc = '2020-11-16T04:25:03Z',
)
#call the methods to ensure they match the output
print(sample1.get_common_name())
print(sample1.get_scientific_name())
print(sample1.get_average_delta13c())
print(sample1.get_sample_date())
print(sample2.get_discrimination_factor(predator_delta13c=-15.5))
